---
title: "Graph Construction Pipeline, Entity Resolution & Temporal Knowledge Graph"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/34_KNOWLEDGE_GRAPH/07_GRAPH_CONSTRUCTION_PIPELINE_AND_TEMPORAL_KG.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass)"
scope: "Practical methods for building and maintaining the corpus knowledge graph: extraction pipeline, entity resolution for finance concepts, temporal versioning (how concepts evolve), and quality assurance."
---
# Graph Construction Pipeline, Entity Resolution & Temporal Knowledge Graph

**Status:** Deep (first pass)
**Scope:** Practical methods for building and maintaining the corpus knowledge graph: extraction pipeline, entity resolution for finance concepts, temporal versioning (how concepts evolve), and quality assurance.

---

## 1. Knowledge Graph Construction Pipeline

### 1.1 Overview

Building a domain knowledge graph from a text corpus (like this quantitative finance collection) follows a standard pipeline:

```mermaid
graph LR
    A[Corpus Files .md] --> B[NLP Extraction]
    B --> C[Entity Recognition]
    C --> D[Relation Extraction]
    D --> E[Entity Resolution]
    E --> F[Graph Assembly]
    F --> G[Validation & QC]
    G --> H[Export: JSON-LD/RDF]
    H --> I[Load: Neo4j/NetworkX]
    I --> J[Query & Visualize]
```

### 1.2 Stage 1: Corpus Ingestion

- **Input**: ~74 division folders, each with multiple `.md` files (3,000–15,000 words each).
- **Parsing**: extract headings, tables, mermaid blocks, LaTeX math, bold terms.
- **Chunking**: split files into semantic units (section-level) for processing.
- **Metadata**: track file path, division number, word count, last-modified date.

### 1.3 Stage 2: Entity Recognition (NER)

Finance-specific NER is harder than general-domain NER because:

- **Ambiguity**: "option" can be a financial instrument or a choice; "call" can be a phone call or an option type; "put" similarly.
- **Domain jargon**: "SABR", "Heston", "LIBOR", "OIS" — not in general NER models.
- **Acronyms**: "VaR", "ES", "CDS", "MBS", "ABS" — context-dependent.
- **Multi-word entities**: "Black-Scholes-Merton", "geometric Brownian motion", "value at risk".

**Approach**:

1. **Dictionary-based matching**: maintain a controlled vocabulary of known entities (models, instruments, datasets, regulations, concepts) extracted from the corpus headings and index files.
2. **Pattern-based rules**: regex for known patterns (e.g., `[A-Z]{2,}` for acronyms, `Model/` prefixes).
3. **LLM-assisted extraction**: use a language model to identify entities and relations from text chunks, then validate against the controlled vocabulary.
4. **Human curation**: for ambiguous cases, flag for manual review.

### 1.4 Stage 3: Relation Extraction

Relations are extracted from:

- **Explicit statements**: "Heston extends Black-Scholes" → `extends` relation.
- **Co-occurrence**: entities appearing in the same section → `co_occurs_with`.
- **Dependency cues**: "requires", "depends on", "uses", "builds on" → typed relations.
- **Structural cues**: heading hierarchy, numbered sections, tables.

**Relation confidence scoring**:

| Confidence | Criteria |
|------------|----------|
| 1.0 | Explicit statement in text |
| 0.8 | Strong co-occurrence in same section + dependency cue |
| 0.6 | Co-occurrence in same file |
| 0.4 | Co-occurrence in same division |
| 0.2 | Inferred from shared prerequisites |

### 1.5 Stage 4: Entity Resolution (ER)

Entity resolution is the hardest problem in KG construction — merging mentions that refer to the same entity while keeping distinct entities separate.

#### 1.5.1 The Problem in Finance

| Challenge | Example |
|-----------|---------|
| Synonyms | "BSM" = "Black-Scholes-Merton" = "Black-Scholes" (same model, different granularity) |
| Acronyms | "VaR" = "value at risk" = "Value-at-Risk" (same concept) |
| Abbreviations | "CDS" = "credit default swap" = "credit derivative" (CDS is a type, not the same) |
| Ambiguity | "option" (instrument) vs. "option" (choice); "call" (option type) vs. "call" (phone) |
| Near-duplicates | "Heston model" vs. "Heston stochastic volatility model" (same model) |
| Versioning | "Basel III" vs. "Basel 2.5" vs. "Basel IV" (different regulations) |

#### 1.5.2 ER Methods

| Method | Description | Finance Application |
|--------|-------------|---------------------|
| Exact match | String equality | "CRSP" always = CRSP dataset |
| Alias dictionary | Curated synonym list | "BSM" → "Black-Scholes-Merton" |
| Fuzzy matching | Edit distance, Jaro-Winkler | "Heston" vs. "Heston model" |
| Embedding similarity | Sentence-transformer cosine | "value at risk" ≈ "VaR" |
| Context disambiguation | Surrounding text features | "option" in derivatives section = instrument |
| Human-in-the-loop | Manual review of ambiguous pairs | "CDS" vs. "credit derivative" |

#### 1.5.3 ER Algorithm

```python
def resolve_entities(mentions, alias_dict, embedding_model, threshold=0.85):
    """
    Resolve entity mentions to canonical entities.
    
    Args:
        mentions: list of (text, context, position) tuples
        alias_dict: curated {alias: canonical_id} mapping
        embedding_model: sentence transformer for similarity
        threshold: cosine similarity threshold for auto-merge
    
    Returns:
        list of canonical entity IDs
    """
    resolved = []
    for text, context, pos in mentions:
        # 1. Exact alias match
        if text.lower() in alias_dict:
            resolved.append(alias_dict[text.lower()])
            continue
        
        # 2. Embedding similarity to known entities
        emb = embedding_model.encode(text)
        best_match = None
        best_sim = 0
        for canon_id, canon_emb in known_entities.items():
            sim = cosine_similarity(emb, canon_emb)
            if sim > best_sim:
                best_sim = sim
                best_match = canon_id
        
        if best_sim >= threshold:
            resolved.append(best_match)
        else:
            # 3. Flag for human review
            resolved.append(f"REVIEW:{text}")
    
    return resolved
```

#### 1.5.4 Finance-Specific Alias Dictionary (Sample)

| Alias | Canonical Entity |
|-------|-----------------|
| BSM, Black-Scholes, BS model | Model/BlackScholesMerton |
| Heston model, Heston stochastic vol | Model/Heston |
| VaR, value at risk, Value-at-Risk | Concept/ValueAtRisk |
| CDS, credit default swap | Instrument/CreditDefaultSwap |
| CRSP | Dataset/CRSP |
| Compustat | Dataset/Compustat |
| FRED | Dataset/FRED |
| ALFRED | Dataset/ALFRED |
| WRDS | Dataset/WRDS |
| TAQ | Dataset/TAQ |
| IBES | Dataset/IBES |
| IvyDB | Dataset/OptionMetricsIvyDB |
| TRACE | Dataset/TRACE |
| MiFID II, MiFID2 | Regulation/MiFID2 |
| Basel III, Basel 3 | Regulation/BaselIII |
| Dodd-Frank, Dodd–Frank Act | Regulation/DoddFrank |
| EMIR | Regulation/EMIR |
| SEC | Institution/SEC |
| Fed, Federal Reserve | Institution/FederalReserve |
| ECB, European Central Bank | Institution/ECB |
| IMF, International Monetary Fund | Institution/IMF |
| BIS, Bank for International Settlements | Institution/BIS |

### 1.6 Stage 5: Graph Assembly

After ER, assemble the graph:

1. **Create nodes**: one per canonical entity, with properties (label, type, division coverage, first/last seen).
2. **Create edges**: typed relations with confidence scores and provenance (source file, section).
3. **Add inverse edges**: for traversal convenience (e.g., `extended_by` ↔ `extends`).
4. **Add properties**: weight, confidence, source count.

### 1.7 Stage 6: Validation & QC

| Check | Method | Action on Failure |
|-------|--------|-------------------|
| Orphan nodes | Nodes with no edges | Review — may be new concepts needing relations |
| Duplicate entities | High embedding similarity pairs | Merge or disambiguate |
| Broken relations | References to non-existent nodes | Fix or remove |
| Coverage gaps | Divisions with no entities | Investigate extraction failure |
| Confidence distribution | % edges by confidence level | Review low-confidence edges |
| Temporal consistency | Entities appearing before their "invention" | Check for anachronisms |

---

## 2. Temporal Knowledge Graph (How Concepts Evolve)

### 2.1 The Problem

The static graph treats "Black-Scholes" as timeless. But concepts evolve:

- **Basel II → Basel III → Basel IV**: regulatory frameworks supersede each other.
- **LIBOR → SOFR**: benchmark rates are replaced.
- **Markowitz → Fama-French → Factor Zoo**: portfolio theory evolves.
- **Machine learning → Deep learning → LLMs**: methods advance.

A temporal KG adds a time dimension: each node/edge has a valid time interval `[valid_from, valid_to)`. This enables queries like "what models were used in 2008?" or "how did VaR regulation change after 2008?"

### 2.2 Temporal Model

Each entity and relation gets temporal properties:

```json
{
  "@id": "qf:Regulation/BaselIII",
  "@type": "qf:Regulation",
  "qf:label": "Basel III",
  "qf:valid_from": "2010-09-12",
  "qf:valid_to": "2023-01-01",
  "qf:superseded_by": "qf:Regulation/BaselIV",
  "qf:jurisdiction": "Global"
}
```

For concepts that don't have a "death" date, `valid_to` is `null` (still active).

### 2.3 Key Temporal Events in Quant Finance

| Year | Event | Graph Impact |
|------|-------|-------------|
| 1973 | Black-Scholes published | New model node + edges |
| 1980 | Heston model | New model node |
| 1988 | Basel I | First Basel regulation |
| 1996 | Basel II amendments | Basel II evolution |
| 2004 | Basel II finalized | Basel II active |
| 2008 | Financial crisis | VaR criticism, model risk focus |
| 2010 | Basel III published | Basel III supersedes Basel II elements |
| 2012 | Dodd-Frank enacted | New US regulation |
| 2013 | MiFID II proposed | EU regulation evolution |
| 2017 | MiFID II effective | MiFID II active |
| 2018 | FRTB finalized | Market risk regulation |
| 2020 | COVID crash | Volatility spike, model stress |
| 2021 | Basel III finalization | Basel III reforms |
| 2022 | Basel IV / FRTB implementation | Basel IV begins |
| 2023 | SOFR replaces LIBOR | Benchmark rate transition |
| 2024+ | AI/LLM in finance | New ML model nodes |

### 2.4 Temporal Query Examples

**Cypher**: Find all regulations active in 2008

```cypher
MATCH (r:Regulation)
WHERE r.valid_from <= date("2008-01-01") AND (r.valid_to IS NULL OR r.valid_to > date("2008-01-01"))
RETURN r.name, r.jurisdiction
```

**Cypher**: Find models that superseded earlier models

```cypher
MATCH (new:Model)-[:supersedes]->(old:Model)
RETURN new.name, old.name, new.valid_from
```

**SPARQL**: Find datasets available before 2000

```sparql
PREFIX qf: <https://quant.finance/kg/>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
SELECT ?dataset WHERE {
  ?dataset a qf:Dataset ;
           qf:valid_from ?vf .
  FILTER(?vf < "2000-01-01"^^xsd:date)
}
```

### 2.5 Temporal Edge Types

| Edge | Meaning | Example |
|------|---------|---------|
| `supersedes` | New entity replaces old | `BaselIV supersedes BaselIII` |
| `evolves_into` | Gradual transformation | `LIBOR evolves_into SOFR` |
| `valid_during` | Entity active in period | `BaselIII valid_during 2010-2023` |
| `introduced_in` | First appearance | `Heston introduced_in 1993` |
| `deprecated_in` | Last use | `LIBOR deprecated_in 2023` |
| `precedes` | Temporal ordering | `BaselII precedes BaselIII` |

### 2.6 Temporal KG Construction

1. **Extract dates**: from publication years, effective dates, version numbers.
2. **Infer intervals**: `valid_from` = first mention or publication date; `valid_to` = supersession date or null.
3. **Add supersession edges**: when a new version is mentioned, link to predecessor.
4. **Validate**: check for temporal inconsistencies (e.g., model used before its publication).

---

## 3. Graph Maintenance

### 3.1 Incremental Updates

When new corpus files are added:

1. Run NER + RE on new files only.
2. Resolve new entities against existing graph (ER step).
3. Add new nodes/edges with `source_count` incremented.
4. Re-run validation checks.
5. Update co-occurrence matrix and dataset-division mapping.

### 3.2 Versioning

- **Graph versioning**: keep snapshots (v1, v2, …) to track evolution.
- **Entity versioning**: when a concept is redefined, create a new version node rather than overwriting.
- **Provenance**: every edge records source file + line number for auditability.

### 3.3 Quality Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| Entity coverage | >95% of indexed terms | % of index terms resolved |
| Relation precision | >90% | Manual sample review |
| Relation recall | >70% | Known relations found |
| ER accuracy | >95% | Manual sample review |
| Orphan rate | <5% | Nodes with no edges |
| Temporal consistency | 100% | No anachronisms |

---

## 4. LLM-Assisted Extraction Details

### 4.1 Prompt Design for Entity/Relation Extraction

Effective prompts for finance KG extraction:

```text
System: You are a financial knowledge extraction system. Extract entities and relations from the given text.

Allowed entity types: Model, Instrument, Concept, Dataset, Regulation, Market, Institution, Method, RiskFactor, AssetClass.
Allowed relation types: extends, prerequisite, applies_to, uses_dataset, regulated_by, implemented_in, requires_method, traded_on, produces, measures, co_occurs_with.

Text: [chunk]

Output JSON: {"entities": [{"text": "...", "type": "...", "context": "..."}], "relations": [{"source": "...", "target": "...", "type": "...", "confidence": 0.0-1.0}]}
```

### 4.2 Confidence Calibration

| Extraction Method | Typical Confidence | Validation Needed |
|-------------------|-------------------|-------------------|
| Explicit "X extends Y" | 0.95+ | Minimal |
| "X is a type of Y" | 0.85 | Low |
| Co-occurrence in section | 0.5–0.7 | Medium |
| LLM-extracted | 0.6–0.9 | High — verify against text |
| Inferred from prerequisites | 0.3–0.5 | High |

### 4.3 Active Learning Loop

1. Run initial extraction on all files.
2. Identify low-confidence edges (< 0.6).
3. Sample 100 edges for human review.
4. Measure precision; if < 90%, adjust prompts or add rules.
5. Re-run on low-confidence subset with improved prompts.
6. Iterate until precision > 95%.

## 5. Quality Metrics & Monitoring

### 5.1 Graph Health Dashboard

| Metric | Current | Target | Alert Threshold |
|--------|---------|--------|-----------------|
| Total entities | ~500 | Growing | — |
| Total relations | ~2,000 | Growing | — |
| Orphan nodes | <5% | <3% | >10% |
| Avg confidence | >0.75 | >0.8 | <0.6 |
| Entity coverage | >95% | >98% | <90% |
| Temporal consistency | 100% | 100% | <100% |
| Last update | <30 days | <14 days | >60 days |

### 5.2 Drift Detection

When new corpus files are added, monitor:

- New entity types appearing (schema drift)
- New relation types not in vocabulary (relation drift)
- Sudden changes in entity frequency (coverage drift)
- Broken references (integrity drift)

## 6. Deployment Options

| Platform | Type | Best For |
|----------|------|----------|
| Neo4j Community | Self-hosted | Development, small graphs |
| Neo4j Aura | Managed cloud | Production, zero-ops |
| Amazon Neptune | Managed cloud | AWS-native, SPARQL+Gremlin |
| NetworkX | Python library | Analysis, prototyping |
| Memgraph | In-memory graph DB | Real-time analytics |
| ArangoDB | Multi-model DB | Document + graph hybrid |
| RDF stores (Jena, Oxigraph, GraphDB) | Semantic web | SPARQL, linked data |

### 6.1 Recommended Architecture for This Corpus

```text
Markdown corpus → Python extraction pipeline → JSON-LD canonical store → 
  ├── Neo4j (property graph, Cypher queries)
  ├── NetworkX (analysis, centrality, communities)
  └── RDF export (SPARQL, inference, FIBO linking)
```

The JSON-LD file is the single source of truth; Neo4j and RDF stores are derived views that can be rebuilt at any time.

## 7. Provenance & Audit Trail

Every node and edge should carry provenance metadata:

```json
{
  "source_file": "05_DERIVATIVES_PRICING/03_heston_model.md",
  "source_section": "2.1 Model Definition",
  "extraction_method": "llm_v1",
  "confidence": 0.87,
  "extracted_at": "2026-11-27T14:00:00Z",
  "human_reviewed": false
}
```

This enables:

- **Auditability**: trace any graph claim back to source text.
- **Reproducibility**: re-run extraction with different prompts/models.
- **Incremental updates**: only re-process changed files.
- **Quality review**: sample edges for human verification.

For edges with `human_reviewed: true`, confidence is set to 1.0 and the reviewer ID is recorded.

## 8. Implementation Stack

| Component | Tool | Purpose |
|-----------|------|---------|
| NER | spaCy + custom rules | Entity extraction |
| Embeddings | sentence-transformers | Entity resolution |
| Graph DB | Neo4j / NetworkX | Storage + traversal |
| RDF export | rdflib | JSON-LD/Turtle serialization |
| Visualization | Mermaid / Neo4j Bloom | Exploration |
| Validation | Custom Python | QC checks |
| Versioning | Git + snapshots | Change tracking |

Canonical references: Hogan et al. (2021) "Knowledge Graphs"; Nickel et al. (2016) on temporal KGs; corpus-internal methodology.
