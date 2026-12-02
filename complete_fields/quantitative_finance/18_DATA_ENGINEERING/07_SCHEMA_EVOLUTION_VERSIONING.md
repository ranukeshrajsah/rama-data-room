---
title: "07 — Schema Evolution and Data Versioning"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/18_DATA_ENGINEERING/07_SCHEMA_EVOLUTION_VERSIONING.md
document_type: document
last_reviewed: 2026-11-30
compatibility: "backward-compatible (new code reads old data with defaults), forward-compatible (old code ignores new columns)."
---
# 07 — Schema Evolution and Data Versioning

## 7.1 The schema evolution problem

Data schemas change over time: new columns are added, columns are renamed or dropped, data types change, nested structures evolve. A robust data system must handle these changes without breaking downstream consumers or requiring full rewrites.

**Challenges:**
- Backward compatibility: can new code read old data?
- Forward compatibility: can old code read new data?
- Full compatibility: both directions work.
- Schema migration: how to transform existing data?




## 7.2 Schema evolution strategies

### 7.2.1 Additive changes

Adding columns is the easiest change — new columns have default values for old rows:

- **Add column:** `ALTER TABLE trades ADD COLUMN settlement_date DATE` — old rows get NULL or default.
- **Add nested field:** add a field to a JSON/Parquet struct — old data lacks the field, new data has it.

**Compatibility:** backward-compatible (new code reads old data with defaults), forward-compatible (old code ignores new columns).

### 7.2.2 Destructive changes

Removing or renaming columns is harder:

- **Drop column:** old data has the column, new data doesn't — old code breaks.
- **Rename column:** requires updating all consumers.
- **Change type:** may require data conversion — `VARCHAR` to `INT`, `FLOAT` to `DOUBLE`.

**Strategies:**
- **Deprecation period:** mark column as deprecated, keep it for a transition period.
- **View layer:** create a view that maps old schema to new schema.
- **Schema registry:** enforce compatibility rules — reject incompatible changes.

### 7.2.3 Schema registries

A **schema registry** (Confluent Schema Registry, AWS Glue Schema Registry) manages schema evolution for streaming data:

- **Compatibility modes:** backward, forward, full, none.
- **Versioning:** each schema version is stored — consumers can specify which version to use.
- **Validation:** producers must register schemas before writing — prevents incompatible changes.

**In finance:** schema registry for market data feeds, order events, and any streaming data with evolving schemas.

## 7.3 Data versioning

### 7.3.1 Table formats with versioning

Modern table formats (Delta Lake, Iceberg, Hudi) provide built-in versioning:

- **Time travel:** query historical versions of a table.
- **Snapshots:** each write creates a snapshot — rollback to any snapshot.
- **Branching:** create branches for experimentation — merge back when ready.
- **Schema evolution:** tracked in metadata — full history of schema changes.

**Example (Delta Lake):**
```sql
-- Query historical version
SELECT * FROM trades VERSION AS OF 5;

-- Time travel to timestamp
SELECT * FROM trades TIMESTAMP AS OF '2024-01-15 10:00:00';

-- Restore to previous version
RESTORE TABLE trades TO VERSION AS OF 3;
```

### 7.3.2 Data version control (DVC)

DVC (Data Version Control) versions data files like Git versions code:

- **Git-like:** `dvc add`, `dvc commit`, `dvc push` — familiar workflow.
- **Large files:** handles GB-TB files efficiently.
- **Remote storage:** S3, GCS, Azure Blob, SSH.
- **Reproducibility:** track which data version was used for each experiment.

**In finance:** DVC for versioning training datasets, model inputs, and research data.

### 7.3.3 Git LFS

Git Large File Storage versions large files in Git:

- **Pointer files:** Git stores pointers, actual files in LFS storage.
- **Git workflow:** familiar `git add`, `git commit`, `git push`.
- **Limitations:** not designed for data pipelines, limited to Git workflows.

## 7.4 Schema evolution in streaming

### 7.4.1 Avro schema evolution

Avro supports schema evolution via schema resolution:

- **Writer schema:** schema used to write data.
- **Reader schema:** schema used to read data.
- **Resolution:** Avro matches fields by name — missing fields get defaults, extra fields are ignored.

**Example:**
```json
// Writer schema (v1)
{
  "type": "record",
  "name": "Trade",
  "fields": [
    {"name": "symbol", "type": "string"},
    {"name": "price", "type": "double"}
  ]
}

// Reader schema (v2) — added field
{
  "type": "record",
  "name": "Trade",
  "fields": [
    {"name": "symbol", "type": "string"},
    {"name": "price", "type": "double"},
    {"name": "quantity", "type": "double", "default": 0.0}
  ]
}
```

Old data (v1) can be read with v2 schema — `quantity` gets default 0.0.

### 7.4.2 Protobuf schema evolution

Protobuf supports backward and forward compatibility:

- **Field numbers:** fields are identified by number, not name — renaming is safe.
- **Reserved fields:** prevent reuse of field numbers.
- **Optional fields:** `optional` keyword for presence tracking.

### 7.4.3 JSON Schema evolution

JSON Schema supports:

- **Additional properties:** `additionalProperties: true` allows extra fields.
- **Versioning:** `$schema` keyword specifies schema version.
- **Validation:** JSON Schema validators check data against schema.

## 7.5 Best practices

1. **Prefer additive changes:** add columns, don't remove or rename.
2. **Use schema registries:** enforce compatibility for streaming data.
3. **Version your schemas:** store schema history, enable rollback.
4. **Test compatibility:** verify old code reads new data and vice versa.
5. **Document changes:** maintain a schema changelog.
6. **Use table formats:** Delta Lake/Iceberg for built-in versioning.
7. **Plan migrations:** deprecate before removing — give consumers time to adapt.

## 7.6 References

- Apache Avro specification: https://avro.apache.org/docs/current/spec.html
- Protocol Buffers documentation: https://protobuf.dev
- Delta Lake documentation: https://delta.io
- Apache Iceberg documentation: https://iceberg.apache.org
- DVC documentation: https://dvc.org
- Confluent Schema Registry documentation: https://docs.confluent.io/platform/current/schema-registry
