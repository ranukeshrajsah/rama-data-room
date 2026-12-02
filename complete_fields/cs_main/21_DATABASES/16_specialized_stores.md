---
id: db-16-specialized-stores
title: "Specialized Data Stores: Graph, Spatial, Vector, and RDF"
domain: databases
subdomain: models
description: "Database systems for specialized data types beyond relational and document: graph databases (property graphs and RDF triple stores), spatial/geospatial databases, vector embedding stores for similarity search, and full-text search engines. Covers data models, query languages, indexing strategies, and when each specialized store is appropriate versus extending a general-purpose database."
abstract: "This treatise surveys database systems optimized for non-tabular data. It covers graph databases—property graphs (Neo4j, Memgraph) vs RDF triple stores (Virtuoso, GraphDB, Stardog)—with their query languages (Cypher, Gremlin, SPARQL) and indexing (index-free adjacency, RDF indexes); spatial databases (PostGIS, Oracle Spatial, SQL Server Spatial) with geometry types and R-tree indexing; vector databases (Pinecone, Weaviate, Milvus, pgvector, Qdrant) with HNSW/IVF-PQ indexing and similarity metrics; and full-text search engines (Elasticsearch, OpenSearch, Solr) with inverted indexes and analyzers. For each, it discusses when to use a specialized store versus extending PostgreSQL or another general-purpose DBMS."
keywords: [graph database, spatial, vector database, RDF, SPARQL, Cypher, PostGIS, pgvector, Elasticsearch, full-text search]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Angles & Gutierrez — 'Survey of Graph Database Models', ACM Computing Surveys 2008"
  - "Open Geospatial Consortium (OGC) Simple Features specification"
  - "Johnson, Douze, Jégou — 'Billion-scale Similarity Search with GPUs', IEEE TPAMI 2021"
  - "PostGIS, pgvector, Neo4j, Elasticsearch documentation"
evidence_class: widely_accepted_practice
related: [db-12-nosql, db-05-indexing, db-13-olap-stores]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/21_DATABASES/16_specialized_stores.md
document_type: document
last_reviewed: 2026-11-25
---

# Specialized Data Stores: Graph, Spatial, Vector, and RDF

## 1. Why Specialized Stores Exist

Relational databases excel at structured, tabular data with known schemas. But modern applications need:
- **Graph traversals**: friends-of-friends, dependency chains, fraud rings—variable-length paths relational joins handle poorly.
- **Geospatial queries**: "find restaurants within 5km"—requires spatial indexing and geometry types.
- **Similarity search**: "find images similar to this one"—requires approximate nearest neighbor over high-dimensional vectors.
- **Full-text search**: "find documents containing 'machine learning'"—requires inverted indexes and text analysis.

Specialized stores optimize for these patterns; general-purpose databases increasingly incorporate them as extensions. The choice depends on workload, scale, and operational complexity.

## 2. Graph Databases

### 2.1 Property Graph Model

Nodes (entities) and relationships (edges) are first-class, both can have properties. Labeled property graph: nodes have labels (e.g., `Person`, `Movie`), relationships have types (e.g., `ACTED_IN`, `DIRECTED`) and properties.

### 2.2 Query Languages

- **Cypher** (Neo4j, openCypher standard): declarative pattern matching.
  ```cypher
  MATCH (p:Person)-[:ACTED_IN]->(m:Movie)
  WHERE p.name = 'Tom Hanks'
  RETURN m.title, m.year
  ORDER BY m.year DESC
  ```
- **Gremlin** (Apache TinkerPop): graph traversal language, imperative style.
- **GQL** (ISO standard, 2024): new standard graph query language.

### 2.3 Indexing

- **Index-free adjacency** (Neo4j): nodes store direct pointers to relationships—traversals are O(1) per hop regardless of graph size.
- **Adjacency lists**: each node stores list of neighbors; efficient for local traversals.
- **Global indexes**: for node/relationship lookup by property.

### 2.4 Systems

- **Neo4j**: native graph DB; Cypher; GDS library for algorithms (PageRank, community detection); ACID transactions.
- **Memgraph**: in-memory graph DB; real-time analytics; Cypher.
- **Amazon Neptune**: managed; supports property graph (Gremlin/openCypher) and RDF (SPARQL).
- **JanusGraph**: open-source; on Cassandra/HBase/Bigtable; Gremlin.
- **ArangoDB**: multi-model; graph + document + key-value.

### 2.5 Use Cases

- Fraud detection (transaction rings).
- Recommendation (collaborative filtering, knowledge graphs).
- Supply chain (dependency analysis).
- Social networks (shortest path, influence).

## 3Non-Relational Data Models

Before diving into specific systems, it's worth clarifying the landscape. "Non-relational" encompasses several distinct models, each optimized for different access patterns:

- **Document**: self-describing JSON/BSON; natural for hierarchical, evolving data.
- **Key-value**: opaque values by key; maximum flexibility, minimal semantics.
- **Wide-column**: sparse multi-dimensional maps; partitioned by row key.
- **Graph**: nodes and edges; optimized for traversal.
- **Time-series**: timestamp-ordered append-mostly data.
- **Vector**: high-dimensional embeddings for similarity search.
- **Spatial**: geometric objects with spatial predicates.

Each model trades query expressiveness for scalability and flexibility. The relational model's strength—declarative set operations over structured data—is also its limitation for irregular, deeply nested, or relationship-heavy data.

## 4. RDF and Semantic Databases

### 4.1 RDF Model

Resource Description Framework: data as **triples** (subject, predicate, object). Example:

```
<http://example.org/alice> <http://xmlns.com/foaf/name> "Alice" .
<http://example.org/alice> <http://xmlns.com/foaf/knows> <http://example.org/bob> .
```

URIs identify resources; literals are values. RDF is the foundation of the Semantic Web and knowledge graphs.

### 4.2 SPARQL

SPARQL is the query language for RDF:

```sparql
PREFIX foaf: <http://xmlns.com/foaf/>
SELECT ?name ?friendName
WHERE {
  ?person foaf:name ?name .
  ?person foaf:knows ?friend .
  ?friend foaf:name ?friendName .
  FILTER(?name = "Alice")
}
```

### 4.3 RDF Stores

- **Virtuoso**: open-source; SPARQL + SQL; used by DBpedia.
- **GraphDB**: commercial; reasoning, federation.
- **Stardog**: commercial; virtual graphs, ML integration.
- **Apache Jena**: framework; TDB2 store; used in research.
- **Blazegraph**: high-performance; used in some knowledge graph projects.

### 4.4 Property Graph vs RDF

| Aspect | Property Graph | RDF |
|---|---|---|
| Model | Nodes/edges with properties | Triples |
| Schema | Optional (schema-less or schema-optional) | Optional (RDFS/OWL for semantics) |
| Query | Cypher, Gremlin, GQL | SPARQL |
| Reasoning | Limited | RDFS/OWL entailment |
| Interop | Lower | High (standards-based) |
| Performance | Better for traversals | Depends on store |

## 5. Spatial and Geospatial Databases

### 5.1 Data Model

Spatial data: points, lines, polygons, multi-geometries, coordinate reference systems (CRS). OGC Simple Features standard defines geometry types.

### 5.2 PostGIS

PostgreSQL extension for geospatial:

```sql
CREATE TABLE places (
  id SERIAL PRIMARY KEY,
  name TEXT,
  geom GEOMETRY(Point, 4326)  -- WGS84
);

CREATE INDEX idx_places_geom ON places USING GIST(geom);

-- Find places within 5km of a point
SELECT name, ST_Distance(geom, ST_MakePoint(-74.006, 40.7128)::geography) AS dist
FROM places
WHERE ST_DWithin(geom::geography, ST_MakePoint(-74.006, 40.7128)::geography, 5000);
```

Features: geometry types, spatial indexes (GiST, SP-GiST), functions (distance, intersection, buffer), CRS transformations, raster support.

### 5.3 Other Systems

- **Oracle Spatial**: comprehensive; raster, network analysis.
- **SQL Server Spatial**: geometry/geography types; spatial indexes.
- **MongoDB**: 2dsphere/2d indexes; geospatial queries.
- **Elasticsearch**: geo_point, geo_shape; geo queries.
- **Specialized**: ArcGIS (Esri), QGIS (desktop), Google BigQuery GIS, Snowflake geospatial.

### 5.4 Spatial Indexing

- **R-tree**: bounding-box hierarchy; standard for 2D/ND.
- **Quadtree**: recursive space partitioning.
- **Geohash/S2/H3**: hierarchical grid systems for geospatial indexing and analytics.
- **k-d tree**: for nearest neighbor in low dimensions.

## 6. Vector and Embedding Stores

### 6.1 The Problem

Embeddings (from models like BERT, CLIP, OpenAI) are high-dimensional vectors (384–3072 dims) where semantic similarity = vector proximity. Finding nearest neighbors in millions/billions of vectors requires specialized indexes.

### 6.2 Similarity Metrics

- **Cosine similarity**: angle between vectors; common for text embeddings.
- **Euclidean (L2)**: straight-line distance.
- **Dot product**: unnormalized similarity.
- **Manhattan (L1)**: grid distance.

### 6.3 Indexing Algorithms

- **HNSW**: hierarchical navigable small world graphs; excellent recall/latency; memory-heavy.
- **IVF (Inverted File)**: cluster centroids; probe nearest clusters.
- **IVF-PQ**: product quantization for compression; 10–20× memory reduction.
- **DiskANN/Vamana**: graph indexes optimized for SSD.
- **ScaNN**: anisotropic quantization; state-of-the-art on billion-scale.

### 6.4 Systems

- **pgvector**: PostgreSQL extension; HNSW and IVFFlat indexes; SQL interface.
- **Pinecone**: managed vector DB; serverless; hybrid search.
- **Weaviate**: open-source; vector + keyword search; GraphQL.
- **Milvus**: open-source; GPU-accelerated; distributed.
- **Qdrant**: Rust; high performance; filtering.
- **Chroma, LanceDB**: embedded/edge vector stores.
- **FAISS** (Facebook): library, not a DB; used by many vector stores.
- **Elasticsearch 8+**: dense_vector field with HNSW.

### 6.5 Hybrid Search

Combine vector similarity with keyword (BM25) and metadata filters. Systems: Weaviate, Pinecone, Elasticsearch, pgvector with `tsvector`. Reciprocal Rank Fusion (RRF) merges result lists.

## 7. Full-Text Search Engines

### 7.1 Inverted Index

Maps terms → posting lists (doc IDs, positions, frequencies). Core of Lucene, Elasticsearch, Solr.

### 7.2 Analysis Pipeline

- **Tokenizer**: split text into tokens.
- **Filter**: lowercase, stem (Porter, Snowball), stopword removal, synonym expansion.
- **N-gram**: for substring/CJK search.

### 7.3 Systems

- **Elasticsearch/OpenSearch**: distributed; near-real-time; rich query DSL; aggregations.
- **Apache Solr**: similar; mature; faceting.
- **Typesense, Meilisearch**: typo-tolerant, fast; simpler ops.
- **PostgreSQL tsvector/tsquery**: built-in full-text; GIN/GiST indexes.

### 7.4 Use Cases

- E-commerce search (Elasticsearch).
- Log search (OpenSearch, Loki).
- Documentation search (Algolia, Typesense).

## 8. When to Use What

| Data Type | Specialized Store | General-Purpose Alternative |
|---|---|---|
| Graph traversals | Neo4j, Neptune, JanusGraph | PostgreSQL recursive CTEs, Apache AGE |
| RDF/semantic | Virtuoso, GraphDB, Stardog | PostgreSQL with RDF extensions (limited) |
| Geospatial | PostGIS (PostgreSQL), Oracle Spatial | MongoDB, Elasticsearch geo |
| Vector similarity | pgvector, Pinecone, Milvus, Qdrant | Elasticsearch 8+, OpenSearch k-NN |
| Full-text | Elasticsearch, OpenSearch, Solr | PostgreSQL tsvector, MySQL FULLTEXT |

**Rule of thumb**: start with PostgreSQL extensions (PostGIS, pgvector, tsvector) for simplicity; graduate to specialized stores when scale, performance, or features demand it.

## 9. Worked Examples: Query Patterns per Store

Concrete queries reveal what each specialized store optimizes for.

**Graph (Cypher, Neo4j):** "Find all accounts within 3 hops of a flagged account, excluding already-reviewed ones":

```cypher
MATCH path = (flagged:Account {id: $flagged_id})-[:TRANSFER*1..3]->(suspect:Account)
WHERE NOT suspect.reviewed = true
RETURN suspect.id, suspect.balance, length(path) AS hops, nodes(path) AS chain
ORDER BY hops;
```

The variable-length pattern `[:TRANSFER*1..3]` is the killer feature—relational databases express this only via recursive CTEs that are far slower and less readable. The graph engine uses index-free adjacency (each node stores direct pointers to neighbors) making traversal O(path length) not O(table scan).

**Vector (pgvector):** "Find the 10 most similar product descriptions to a query embedding":

```sql
CREATE INDEX ON products USING hnsw (embedding vector_cosine_ops);

SELECT product_id, name,
       embedding <=> $query_embedding AS distance
FROM products
ORDER BY embedding <=> $query_embedding
LIMIT 10;
```

The `<=>` operator computes cosine distance; the HNSW index makes it approximate (recall ~95%) but fast (milliseconds vs seconds for exact scan). For exact results, drop the index or use `SET hnsw.ef_search = 1000`.

**Full-text (Elasticsearch):** "Search documents for 'database' OR 'storage' near 'optimization', boost title matches":

```json
{
  "query": {
    "bool": {
      "must": [
        {"multi_match": {"query": "database storage optimization",
                         "fields": ["title^3", "body"], "type": "best_fields"}}
      ],
      "should": [
        {"match_phrase": {"body": "query optimization"}}
      ]
    }
  }
}
```

Inverted index + BM25 scoring + phrase queries + field boosting—capabilities no relational engine matches natively.

**Spatial (PostGIS):** "Find all stores within 5km of a point, ordered by distance":

```sql
SELECT store_id, name,
       ST_Distance(location, ST_SetSRID(ST_MakePoint(-73.98, 40.75), 4326)::geography) AS dist_m
FROM stores
WHERE ST_DWithin(location, ST_SetSRID(ST_MakePoint(-73.98, 40.75), 4326)::geography, 5000)
ORDER BY dist_m;
```

GiST index on `location` prunes by bounding box; `geography` type gives meter-accurate distance on spheroid.

## 10. The Convergence Trend

PostgreSQL has absorbed most specialized capabilities:

- **PostGIS** → spatial types, GiST indexes, geometry functions.
- **pgvector** → vector similarity with HNSW/IVF indexes.
- **tsvector/tsquery** → full-text search with ranking.
- **Apache AGE** → openCypher graph queries in PostgreSQL.
- **JSONB + GIN** → document-like queries.

This convergence means the "specialized store" decision is increasingly about **scale and operational model**, not capability. A startup can run PostgreSQL for everything; a hyperscaler needs Neo4j for petabyte-scale graph traversal and Pinecone for billion-vector search. The specialized stores survive because their access patterns are fundamentally different at scale—not because PostgreSQL can't do them at all.

## 11. Exercises

1. **Graph vs recursive CTE.** Write the "3-hop transfer" query in both Cypher and PostgreSQL recursive CTE. Estimate performance on 10M nodes/50M edges and explain why graph wins.

2. **Vector recall tuning.** An HNSW index returns 90% recall@10. Describe how you'd diagnose whether that's acceptable for your use case and how to improve it (ef_search, M parameter, index rebuild).

3. **Full-text relevance.** Design an Elasticsearch mapping for a product catalog with fields: title, description, tags, brand. Write a query that boosts title matches 3× and filters by brand. Explain BM25 vs TF-IDF.

4. **Spatial index choice.** Compare GiST vs SP-GiST vs BRIN for a `location` column on 100M points. When does each win?

5. **Polyglot vs convergence.** Argue for and against using PostgreSQL extensions for everything vs specialized stores. Consider: operational complexity, feature depth, scale limits, team expertise, cost.

## 12. Summary

Specialized data stores exist because different data shapes demand different access patterns. Graph databases excel at traversal; spatial databases at geometric predicates; vector stores at similarity search; full-text engines at term matching. The trend is convergence—PostgreSQL absorbs PostGIS, pgvector, and tsvector; Elasticsearch adds vector search; graph databases add SQL interfaces. The polyglot persistence era is giving way to "one database, many models"—but understanding the specialized models remains essential for choosing the right tool.

## 13. Index Internals: HNSW and R-tree

### 13.1 HNSW: Hierarchical Navigable Small World

HNSW builds a multi-layer graph over vectors. Intuition: a navigable small-world graph has the property that any node can reach any other in O(log n) hops via greedy routing—like social networks where you find a stranger through mutual acquaintances.

Construction: insert vectors level by level. Each vector gets a random level (exponentially decreasing probability); higher layers contain fewer nodes forming a sparse "highway" graph for long-range navigation; the bottom layer contains all nodes for fine-grained search. Each node connects to its M nearest neighbors per layer (plus M_max for the bottom layer).

Search: start at the top layer, greedily walk to the nearest neighbor until no improvement; drop to the next layer and repeat; at the bottom layer, collect the ef nearest candidates. The result is approximate—recall depends on `ef_search` (search width) and `M` (connectivity). Typical recall@10 of 95%+ at sub-millisecond latency on million-scale indexes; billion-scale needs IVF-PQ or DiskANN to fit in memory/SSD.

Memory cost: each node stores M neighbor IDs (8 bytes each) plus the vector itself. For 1536-dim float32 vectors at M=16: ~6 KB vector + ~130 B links ≈ 6.1 KB/vector → 1M vectors ≈ 6 GB. This is why vector indexes are memory-hungry and why quantization (PQ, SQ) matters at scale.

### 13.2 R-tree: Bounding-Box Hierarchy

The R-tree indexes spatial objects by their minimum bounding rectangles (MBRs). Structure: leaf nodes hold up to M entries (object pointer + MBR); internal nodes hold up to M child MBRs. Insertion chooses the subtree needing least area enlargement; splits when a node overflows.

Query "find all points within polygon P": traverse from root, pruning any subtree whose MBR doesn't intersect P. For uniformly distributed points this visits O(log n + k) nodes; for skewed data (all points in one city), MBR overlap degrades and the index degenerates toward a scan—why geohash/S2/H3 grid indexes complement R-trees for analytics workloads.

GiST (PostgreSQL's generalized search tree) is a balanced-tree framework where each opclass supplies its own consistent penalty/union functions—PostGIS uses it for geometry, tsvector for text, and even exclusion constraints (`btree_gist`) for "no overlapping reservations."

## 14. Worked Example: Recall, Latency, and the ANN Trade-off

Exact k-NN over 10M vectors of 768 dims: compute 10M dot products = ~15 GB of memory traffic per query → ~100 ms on modern hardware (memory-bandwidth bound). HNSW with ef_search=100: ~100 distance computations + graph traversal → ~1 ms, recall@10 ≈ 0.95.

The trade: you give up 5% of true neighbors to gain 100× speed. Whether that's acceptable depends on the use case:

- **Recommendation "people also bought"**: missing the 10th-best neighbor is invisible → ANN fine.
- **Duplicate detection for legal documents**: missing a near-duplicate has compliance cost → use exact search or ef_search=1000.
- **Fraud ring detection**: one missed link can break the chain → hybrid: ANN for candidate generation, exact re-ranking of top-100.

A common production pattern is **two-stage retrieval**: ANN index returns top-1000 candidates (~1 ms), then exact distance computation re-ranks them (~10 ms total). This recovers most of the recall loss at a fraction of exact-scan cost.

## 15. Additional Exercises

6. **HNSW sizing.** A vector store holds 50M embeddings at 1024 dims float32 with M=32. Estimate index RAM and recommend a quantization scheme (PQ with 8-bit codes, or SQ to int8) to fit a 64 GB node.

7. **R-tree degradation.** Explain why an R-tree on points clustered in a few dense cities performs worse than on uniform points, and how a geohash-prefix index (e.g., S2 cells) fixes it.

8. **Hybrid search fusion.** Given BM25 scores and cosine similarities for the same query returning different rankings, implement Reciprocal Rank Fusion (RRF) with k=60 and explain why rank-based fusion beats score normalization.

9. **Graph traversal comparison.** Write the "shortest path between two users" query in Cypher and explain why a relational recursive CTE on an edge table is asymptotically worse for graphs with high average degree.

## 16. Further Reading

- Malkov & Yashunin, *Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs* (IEEE TPAMI 2020) — the HNSW paper.
- Angles & Gutierrez, *Survey of Graph Database Models* (ACM Computing Surveys 2008).
- Beckmann et al., *The R*-tree: An Efficient and Robust Access Method* (SIGMOD 1990).
- Johnson, Douze, Jégou, *Billion-scale Similarity Search with GPUs* (IEEE TPAMI 2021) — FAISS and large-scale ANN.
- OGC Simple Features specification — geometry model standard.

## 17. When PostgreSQL Extensions Stop Being Enough

The convergence trend has real limits. PostgreSQL extensions hit walls at scale:

- **pgvector**: HNSW index builds are single-node and memory-bound; billion-scale needs a distributed vector store (Milvus, Pinecone, Qdrant) or sharded pgvector with Citus.
- **PostGIS**: excellent to ~hundreds of millions of geometries; beyond that, dedicated geospatial systems (H3-partitioned BigQuery, specialized GIS backends) or columnar spatial indexes outperform.
- **tsvector**: fine for millions of documents; Elasticsearch/OpenSearch win on tens of millions+ with complex relevance tuning, typo tolerance, and faceted aggregation.
- **Apache AGE / SQL/PGQ**: graph queries in PostgreSQL work for modest graphs; variable-length traversals over billions of edges still favor Neo4j/Neptune's index-free adjacency.

The decision rule: **PostgreSQL-first until a measured bottleneck appears, then extract the hot path to a specialized store**. This "extract on evidence" approach avoids premature polyglot complexity while keeping escape hatches open. The anti-pattern is adopting five specialized databases on day one because "that's what the architecture diagram showed."

## 18. Summary of Trade-offs

Specialized stores buy performance and ergonomics for their domain at the cost of operational surface area. Each adds a system to monitor, back up, secure, and staff. The modern default—PostgreSQL with PostGIS, pgvector, and tsvector—covers the long tail of needs at small-to-medium scale; specialized stores earn their complexity only when a workload demonstrably exceeds what extensions deliver. Understanding *why* each store exists (access pattern, not data type) is what lets you make that call correctly.
