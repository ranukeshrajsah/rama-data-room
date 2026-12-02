---
title: "12 — Cloud Object Storage"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/18_DATA_ENGINEERING/12_CLOUD_OBJECT_STORAGE.md
document_type: document
last_reviewed: 2024-01-15
in_finance: "S3 for data lakes, market data archives, model artifacts, backups."
---
# 12 — Cloud Object Storage

## 12.1 Object storage fundamentals

**Object storage** stores data as objects (files) in a flat namespace — no hierarchy like file systems. Objects consist of: data, metadata (key-value pairs), and a unique identifier (key/URI). Examples: AWS S3, Google Cloud Storage (GCS), Azure Blob Storage.

**Key properties:**
- **Durability:** 11 nines (99.999999999%) — data is replicated across multiple data centers.
- **Scalability:** virtually unlimited storage — petabytes to exabytes.
- **Cost-effective:** ~$0.02/GB/month for standard storage — 10-100x cheaper than block storage.
- **HTTP API:** access via REST API — no mount required.
- **Eventual consistency:** strong consistency for new objects, eventual for overwrites/deletes.

## 12.2 AWS S3

S3 is the dominant object storage service:

- **Buckets:** top-level containers — globally unique names.
- **Objects:** files with keys (paths) — `s3://bucket/path/to/file.parquet`.
- **Storage classes:** Standard, Infrequent Access, Glacier, Deep Archive — tiered by access frequency.
- **Lifecycle policies:** automatic tiering/expiration — move old data to cheaper storage.
- **Versioning:** keep multiple versions of objects — for audit and recovery.
- **Encryption:** server-side encryption (SSE-S3, SSE-KMS, SSE-C) — at rest and in transit.
- **Event notifications:** trigger Lambda/ SNS/SQS on object events.

**In finance:** S3 for data lakes, market data archives, model artifacts, backups.

### 12.2.1 S3 storage classes

| Class | Cost/GB/month | Retrieval | Use case |
|---|---|---|---|
| Standard | $0.023 | Immediate | Hot data, frequent access |
| Infrequent Access | $0.0125 | Immediate | Warm data, infrequent access |
| Glacier Instant | $0.004 | Milliseconds | Cold data, rare access |
| Glacier Flexible | $0.0036 | Minutes-hours | Archive, compliance |
| Deep Archive | $0.00099 | Hours | Long-term archive |

## 12.3 Google Cloud Storage (GCS)

GCS is GCP's object storage:

- **Buckets:** top-level containers — globally unique names.
- **Objects:** files with names — `gs://bucket/path/to/file.parquet`.
- **Storage classes:** Standard, Nearline, Coldline, Archive — similar to S3.
- **Autoclass:** automatic tiering based on access patterns.
- **Strong consistency:** strong consistency for all operations.
- **Integration:** BigQuery, Dataproc, Vertex AI — native GCP integration.

## 12.4 Azure Blob Storage

Azure Blob Storage is Azure's object storage:

- **Storage accounts:** top-level containers — contain containers.
- **Containers:** logical groupings — similar to buckets.
- **Blobs:** files with names — `https://account.blob.core.windows.net/container/blob`.
- **Storage tiers:** Hot, Cool, Cold, Archive — similar to S3.
- **Integration:** Azure Synapse, Databricks, HDInsight — native Azure integration.

## 12.5 Object storage for data lakes

### 12.5.1 Data lake architecture

```
Object Storage (S3/GCS/Azure Blob)
├── raw/          # Raw data as ingested
├── processed/    # Cleaned, transformed data
├── curated/      # Business-ready data
└── archive/      # Historical data
```

**Table formats** (Delta Lake, Iceberg, Hudi) add ACID transactions and schema management on top of object storage.

### 12.5.2 Performance optimization

- **Partitioning:** organize data by partition keys — `date=2024-01-15/symbol=AAPL/`.
- **File size:** aim for ~128 MB files — too small = overhead, too large = poor parallelism.
- **Compression:** compress data before upload — Parquet with Snappy/Zstd.
- **CDN:** use CloudFront/Cloud CDN for frequently accessed data.
- **Regional storage:** store data in the same region as compute — avoid cross-region latency.

### 12.5.3 Cost optimization

- **Lifecycle policies:** automatically move old data to cheaper storage classes.
- **Intelligent tiering:** S3 Intelligent-Tiering automatically moves data between access tiers.
- **Compression:** compress data before upload — reduces storage and transfer costs.
- **Delete unused data:** implement retention policies — delete data that's no longer needed.
- **Monitor costs:** use cloud cost management tools — AWS Cost Explorer, GCP Billing, Azure Cost Management.

## 12.6 References

- AWS S3 documentation: https://docs.aws.amazon.com/s3
- Google Cloud Storage documentation: https://cloud.google.com/storage/docs
- Azure Blob Storage documentation: https://learn.microsoft.com/en-us/azure/storage/blobs
- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly.
- Armbrust, M. et al. (2021). *Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics*. CIDR.
