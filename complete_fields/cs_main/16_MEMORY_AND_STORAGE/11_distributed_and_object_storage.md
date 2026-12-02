---
id: memstor-011
title: Distributed and Object Storage
domain: memory_and_storage
subdomain: distributed_storage
abstract: Large-scale storage systems — distributed filesystems (HDFS, CephFS, GlusterFS), object storage (S3, Swift, Ceph RGW), erasure coding, replication strategies, consistency models, and the architecture of cloud storage services.
keywords: [distributed storage, object storage, HDFS, Ceph, S3, erasure coding, replication, consistency, CAP theorem, storage cluster]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Hadoop HDFS documentation", "Ceph architecture documentation", "Amazon S3 documentation", "Gibson & Van Meter — LAN-Based Solutions for Network File Systems"]
evidence_class: widely_accepted_practice
related: ["memstor-009", "memstor-010", "memstor-012", "memstor-014"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/16_MEMORY_AND_STORAGE/11_distributed_and_object_storage.md
document_type: document
last_reviewed: 2026-11-25
---

# Distributed and Object Storage






## 1. Introduction

Distributed storage systems scale beyond the capacity and performance of a single storage array by spreading data across multiple nodes. They provide durability through replication or erasure coding, scalability through horizontal expansion, and availability through failure tolerance. Object storage — the dominant model for cloud and large-scale systems — stores data as opaque objects (key-value pairs) rather than files or blocks, simplifying the interface and enabling massive scale.

This treatise covers distributed filesystems (HDFS, CephFS, GlusterFS), object storage (S3, Swift, Ceph RGW), erasure coding and replication strategies, consistency models, and the architecture of cloud storage services. It builds on the RAID and filesystem treatises and complements the storage reliability treatise.

## 2. Distributed Filesystems

### 2.1 HDFS (Hadoop Distributed File System)

HDFS is the storage layer of the Hadoop ecosystem, designed for batch processing of large datasets. It uses a master-slave architecture:

- **NameNode**: master node storing metadata (file system tree, block locations). Typically 2 NameNodes (active + standby) for HA.
- **DataNodes**: slave nodes storing data blocks. Each block is replicated (default 3×) across DataNodes.
- **Blocks**: data is split into large blocks (128 MB default) for efficient sequential I/O.

HDFS is optimized for throughput (batch processing) over latency (interactive access). It uses rack awareness to place replicas on different racks for fault tolerance. HDFS is being supplemented by object storage (S3, Azure Blob) in modern Hadoop deployments.

### 2.2 CephFS

CephFS is a POSIX-compliant distributed filesystem built on Ceph. It uses the Ceph storage cluster (RADOS) for object storage and a metadata service (MDS) for file system metadata. CephFS supports snapshots, quotas, and ACLs. It's used in OpenStack, Kubernetes (via CSI), and enterprise environments.

**Architecture**: CephFS clients talk to MDS for metadata and to OSDs (Object Storage Daemons) for data. Data is stored as objects in RADOS, which uses CRUSH (Controlled Replication Under Scalable Hashing) for placement and erasure coding or replication for durability.

### 2.3 GlusterFS

GlusterFS is a scale-out distributed filesystem that aggregates storage nodes into a single namespace. It uses translators (modules) for features like replication, striping, and quotas. GlusterFS is used in NAS appliances and enterprise storage.

**Architecture**: GlusterFS uses a brick-based model where each brick is a directory on a storage node. Volumes are composed of bricks with various translators (AFR for replication, DHT for distribution, stripe for striping).

## 3. Object Storage

### 3.1 S3 (Amazon Simple Storage Service)

S3 is the dominant object storage service, storing data as objects (key-value pairs) in buckets. S3 provides:

- **Scalability**: virtually unlimited capacity and request rate.
- **Durability**: 99.999999999% (11 9s) durability via replication and erasure coding.
- **Consistency**: strong consistency for PUT/DELETE, eventual consistency for LIST (improved to strong in 2020).
- **API**: REST API for PUT, GET, DELETE, LIST operations.

S3 is used for backups, static websites, data lakes, and application storage. It's the de facto standard for cloud object storage.

### 3.2 Ceph RGW (RADOS Gateway)

Ceph RGW provides S3-compatible object storage on top of Ceph. It supports S3 API, Swift API, and AWS IAM integration. Ceph RGW is used in private clouds and on-premises object storage.

### 3.3 Swift (OpenStack)

Swift is OpenStack's object storage service, providing S3-compatible API and eventual consistency. It's used in OpenStack deployments for cloud storage.

## 4. Durability: Replication and Erasure Coding

### 4.1 Replication

Replication stores multiple copies of data across nodes. Common schemes:

- **2× replication**: two copies on different nodes. Simple but 2× storage overhead.
- **3× replication**: three copies. HDFS default. Tolerates 2 node failures.
- **Erasure coding**: data is split into k data fragments and m parity fragments; any k of k+m fragments can reconstruct the data. For example, 10+4 erasure coding tolerates 4 failures with 40% overhead (vs. 3× replication's 200% overhead).

### 4.2 Erasure coding

Erasure coding (e.g., Reed-Solomon) is more storage-efficient than replication for large-scale systems. It's used in Ceph, HDFS (Hadoop 3.x), and object storage. Trade-offs:

- **Storage efficiency**: 10+4 uses 1.4× storage vs. 3× for replication.
- **Performance**: erasure coding has higher CPU overhead and latency for small writes.
- **Rebuild**: erasure coding rebuild is more complex than replication but more efficient for large failures.

### 4.3 Consistency models

Distributed storage must choose a consistency model:

- **Strong consistency**: reads always return the latest write. Requires coordination (e.g., Paxos, Raft).
- **Eventual consistency**: reads may return stale data; consistency is achieved eventually. Simpler and faster but can surprise applications.
- **Read-your-writes**: a client always sees its own writes. Common in practice.

S3 provides strong consistency for PUT/DELETE (since 2020) but eventual consistency for LIST. Ceph provides strong consistency for RADOS but eventual consistency for RGW (unless configured otherwise).

## 5. Architecture of Cloud Storage

### 5.1 Multi-tenancy

Cloud storage is multi-tenant: multiple customers share the same infrastructure. Isolation is provided through:
- **Namespaces**: separate buckets/containers per tenant.
- **Authentication/authorization**: IAM policies, access keys.
- **Encryption**: per-tenant encryption keys.
- **Rate limiting**: per-tenant quotas.

### 5.2 Scalability

Cloud storage scales horizontally: add more nodes to increase capacity and throughput. The architecture must handle:
- **Metadata scaling**: billions of objects require distributed metadata services.
- **Request routing**: requests must be routed to the correct node efficiently.
- **Load balancing**: distribute requests evenly across nodes.

### 5.3 Durability and availability

Cloud storage achieves durability through:
- **Replication/erasure coding**: data survives node/disk failures.
- **Geographic distribution**: replicas in multiple regions for disaster recovery.
- **Checksums**: detect and repair corruption.

Availability is achieved through:
- **Redundancy**: multiple replicas/copies.
- **Failover**: automatic failover to healthy nodes.
- **Load balancing**: distribute requests to avoid hotspots.

## 6. Performance Considerations

### 6.1 Latency vs. throughput

Object storage is optimized for throughput (large objects, batch operations) over latency (small random I/O). For latency-sensitive workloads, caching (CDN, local SSD cache) is essential.

### 6.2 Small object problem

Object storage has overhead per object (metadata, request processing). For workloads with many small objects (e.g., photos, documents), the overhead can dominate. Solutions: batch operations, object aggregation, or using a filesystem instead.

### 6.3 Consistency vs. performance

Strong consistency requires coordination, which adds latency. Eventual consistency is faster but can surprise applications. The choice depends on the workload's requirements.

## 7. S3 Request Anatomy: From Client to Disk

A `PUT /bucket/key` request traverses multiple layers:

1. **Client**: signs the request (SigV4), sends HTTPS to the S3 endpoint.
2. **Load balancer / API gateway**: terminates TLS, routes to an S3 frontend server.
3. **Frontend server**: authenticates, authorizes (IAM policy), parses the request, determines the bucket's placement group and replication policy.
4. **Placement service**: maps the bucket to storage nodes — which nodes hold the data, which are replicas, which are erasure-coded shards.
5. **Storage nodes**: the actual data is written to multiple nodes (typically 3 replicas for small objects, erasure-coded shards for large). Each node writes to its local filesystem and returns an acknowledgment.
6. **Response**: the frontend aggregates acknowledgments and returns success only after quorum is reached.

The quorum is critical: for 3-replica writes, all 3 must ack (or 2 of 3 for some configs); for erasure-coded writes, k+m shards must be written. A write isn't durable until quorum — this is why S3 offers 99.999999999% (11 nines) durability: the probability of losing enough nodes simultaneously to lose quorum is astronomically low.

### 7.1 Erasure coding math

Reed-Solomon (k+m) encoding splits data into k data shards and m parity shards, any k of which can reconstruct the original. For example, 10+4 (k=10, m=4) tolerates 4 simultaneous shard losses with 40% overhead vs. 200% for 3-replica. The trade-off: reads require fetching k shards (more IOPS), writes require computing parity (CPU cost), and reconstruction is expensive. S3 uses erasure coding for objects >64 MB (threshold varies) because the overhead amortizes; small objects stay replicated.

## 8. Consistency Models in Practice

### 8.1 S3's strong consistency

Since December 2020, S3 provides **strong read-after-write consistency** for all operations: after a `PUT` returns success, any subsequent `GET` or `LIST` sees the object. Before that, S3 was eventually consistent for overwrites and deletes — a `PUT` followed immediately by `GET` might return the old version. The change required rearchitecting the metadata layer to synchronize writes across all frontend servers before acknowledging.

### 8.2 DynamoDB and eventual consistency

DynamoDB offers **eventual consistency** by default: writes are acknowledged after quorum (e.g., 2 of 3 replicas), but reads may hit a replica that hasn't seen the write yet. **Strongly consistent reads** are available at extra cost (they contact the leader or all replicas). This is the CAP theorem in practice: you choose consistency (strong reads, slower) or availability/partition tolerance (eventual reads, faster). DynamoDB's design assumes most workloads tolerate eventual consistency — a social feed can show slightly stale data, a bank balance cannot.

### 8.3 Ceph's CRUSH and PGs

Ceph distributes data via **CRUSH** (Controlled Replication Under Scalable Hashing): objects are mapped to **Placement Groups (PGs)**, and PGs are mapped to OSDs (Object Storage Daemons) via a hash of the PG ID and the cluster map. This gives deterministic placement without a central directory — any node can compute where data lives. When the cluster topology changes (node added/removed), CRUSH remaps only the affected PGs, minimizing data movement. Erasure-coded pools (e.g., 8+3) use CRUSH to place shards across failure domains (racks, datacenters).

## 10. Deep Dive: Ceph's Architecture

Ceph is the most architecturally sophisticated open-source distributed storage system. Its components:

- **Monitors (MON)**: maintain the cluster map (which OSDs are up, which PGs exist, what the CRUSH map is). Typically 3 or 5 for quorum. Clients contact monitors to get the latest map.
- **OSDs (Object Storage Daemons)**: one per disk, managing that disk's data. OSDs heartbeat to monitors, handle replication/erasure coding, and serve client I/O. A typical node runs 4–12 OSDs.
- **Managers (MGR)**: provide dashboards, telemetry, and orchestration (PG balancing, scrub scheduling).
- **MDS (Metadata Server)**: only for CephFS; manages the filesystem namespace. Multiple active MDSs shard the directory tree for scale.
- **RGW (RADOS Gateway)**: S3/Swift-compatible API frontend, translating object operations to RADOS operations.

**RADOS** (Reliable Autonomic Distributed Object Store) is the core: a consistent, distributed object store where every operation is a transaction on a PG. PGs are the unit of replication — typically 50–200 PGs per OSD for balance. When an OSD fails, its PGs are remapped to surviving OSDs and data is rebalanced automatically.

Ceph's genius is **CRUSH**: no central directory maps objects to locations. Any client can compute placement from the cluster map + object name, so the system scales to thousands of nodes without a metadata bottleneck. The trade-off is complexity — Ceph has a steep learning curve and many tunables (`osd_pool_default_size`, `pg_num`, `crush_chooseleaf_type`).

## 11. Exercises

1. **S3 durability math.** S3 claims 11 nines durability. If each node has 0.5% annual failure rate and objects are stored on 3 nodes, compute the probability of losing all 3 in a year. Compare with erasure-coded 10+4 storage (needs 5 failures to lose data).

2. **Erasure coding reconstruction.** Implement a simple Reed-Solomon encoder/decoder in Python: split a file into k=4 data shards + m=2 parity shards, simulate losing 2 shards, and reconstruct. Measure the CPU overhead vs. replication.

3. **Consistency test.** Write a script that does `PUT` then immediately `GET` on S3 (strong consistency) vs. DynamoDB (eventual). Run 1000 iterations and count stale reads on DynamoDB. Explain why S3's change required rearchitecting.

4. **CRUSH placement simulation.** Implement a simplified CRUSH: hash PG IDs to OSDs, simulate adding/removing a node, and measure what fraction of PGs get remapped. Compare with consistent hashing's behavior.

5. **Cost comparison.** Compare S3 Standard ($0.023/GB/month) vs. S3 Glacier ($0.004/GB/month + retrieval fees) vs. self-hosted Ceph (hardware + ops). For a 1 PB archive with 1% monthly retrieval, which is cheapest over 3 years?

## 10. Conclusion

Distributed and object storage scale beyond the limits of single storage arrays, providing durability, scalability, and availability for large-scale systems. Object storage (S3, Ceph RGW, Swift) is the dominant model for cloud and data-intensive workloads. Understanding these systems is essential for cloud architecture, data engineering, and storage system design.

## 12. HDFS Internals: Block Reports, Replication, and Rack Awareness

HDFS's architecture is deliberately simple — a single NameNode for metadata, DataNodes for data — but the details matter:

- **Blocks and replication.** Files are split into 128 MB blocks (configurable). Each block is replicated 3× by default across different DataNodes, with a rack-awareness constraint: the 3 replicas go to 3 different racks (or 2 racks with 2 replicas on one). This ensures a single rack failure doesn't lose data.
- **Block reports.** Each DataNode periodically sends a *block report* to the NameNode listing all blocks it holds. The NameNode uses these to compute the global block→datanode map and detect under/over-replicated blocks. Block reports are large (a 100 TB DataNode with 128 MB blocks has ~800K blocks) and are throttled to avoid overwhelming the NameNode.
- **Write pipeline.** A client write goes to the first DataNode in the pipeline, which forwards to the second, which forwards to the third. Data flows in a pipeline — each node writes to disk and forwards simultaneously, so the write is only as slow as the slowest node. The NameNode only chooses the pipeline; it doesn't proxy data.
- **NameNode bottleneck.** The NameNode is a single point of failure and a scalability limit — all metadata operations go through it. HA is achieved with an Active/Standby pair using QJM (Quorum Journal Manager) or NFS-based shared edits. For very large clusters, the NameNode can become CPU/memory-bound; federation (multiple independent namespaces) is the workaround.
- **Erasure coding (Hadoop 3.x).** HDFS-EC replaces replication with Reed-Solomon coding for cold data: a 6+3 scheme (6 data + 3 parity) uses 1.5× storage vs. 3× for replication, tolerating 3 failures. EC is for write-once-read-rarely data (archives); hot data stays replicated because EC has higher read/write latency.

## 13. CRUSH: Ceph's Placement Algorithm in Detail

CRUSH (Controlled Replication Under Scalable Hashing) is Ceph's answer to "where does this object live?" — and its key property is that *any* node can compute the answer without consulting a central directory.

The algorithm:

1. **Input**: an object name (or PG ID) and the cluster map (the CRUSH map describing the hierarchy of datacenters → racks → hosts → devices).
2. **Hash**: the object name is hashed to a 32-bit value.
3. **Bucket selection**: the hash selects a bucket in the CRUSH map's hierarchy — typically a failure domain like a rack or host.
4. **Device selection**: within the bucket, the hash selects specific devices (OSDs) using a pseudo-random but deterministic algorithm that considers weights (device capacity) and failure domains.
5. **Replication**: for replicated pools, CRUSH selects N devices across different failure domains. For erasure-coded pools, it selects k+m shards across failure domains.

The result is deterministic: the same object name always maps to the same devices *given the same cluster map*. When the map changes (node added/removed), only the affected PGs are remapped — CRUSH's design minimizes data movement during topology changes.

CRUSH's parameters matter:
- `chooseleaf_type`: the failure domain for replica placement (e.g., `rack` means replicas go to different racks).
- `pg_num`: number of placement groups per pool — more PGs = better balance but more metadata overhead. Rule of thumb: ~50–200 PGs per OSD.
- `crush_chooseleaf_attempts`: how many times to retry finding a valid placement before giving up.

## 14. Object Storage Consistency and Versioning

S3's consistency model has evolved:

- **Pre-2020**: eventual consistency for overwrites and deletes — a `PUT` followed by `GET` might return the old version. This caused real bugs (users seeing stale data, deleted objects reappearing).
- **Post-2020**: strong read-after-write consistency for all operations — after `PUT`/`DELETE` returns success, any subsequent `GET`/`LIST` sees the change. This required rearchitecting the metadata layer to synchronize writes across all frontend servers before acknowledging.

**Versioning** adds another layer: S3 buckets can have versioning enabled, where every `PUT` creates a new version and `DELETE` creates a delete marker. This enables:
- **Point-in-time recovery**: restore any previous version.
- **Protection against accidental deletion**: deleted objects are recoverable.
- **Audit trail**: every change is preserved.

The cost: storage grows (old versions accumulate), and lifecycle policies are needed to expire old versions. Versioning is essential for backup/DR but adds complexity for applications that don't need it.

## 15. Erasure Coding in Practice: The Small-Write Problem

Erasure coding (k+m) splits data into k data shards and m parity shards. For reads, you need any k shards; for writes, you must write all k+m shards and compute parity. The problems:

- **Small writes**: writing 4 KB to a 10+4 erasure-coded object requires reading all 10 existing data shards + 4 parity shards, computing new parity, and writing all 14 shards — a 14× write amplification. This is why S3 uses replication for small objects and erasure coding only for objects >64 MB (where the overhead amortizes).
- **Partial stripe writes**: even for large objects, updating a small portion requires reading the full stripe, modifying it, recomputing parity, and writing back — similar to RAID-5's write penalty.
- **Reconstruction cost**: recovering a lost shard requires reading k shards and running Reed-Solomon decode — CPU-intensive but parallelizable.

**Solutions**:
- **Local reconstruction codes (LRC)**: add local parity groups so a single shard loss can be recovered from a small subset, reducing reconstruction I/O.
- **Regenerating codes**: reduce repair bandwidth by having helpers send encoded data instead of raw shards.
- **Hybrid schemes**: replicate small objects, erasure-code large ones (S3's approach); or use RAID-1 for hot data and erasure coding for cold (Ceph's approach).

## 16. Distributed Storage Failure Scenarios

| Failure | Impact | Mitigation |
|---|---|---|
| Single disk failure | One shard/replica lost | Erasure coding or replication tolerates it |
| Single node failure | All shards on that node lost | Replicas/EC across nodes; CRUSH remaps |
| Rack failure | Multiple nodes lost | Replicas across racks; EC across failure domains |
| Region failure | Entire site lost | Cross-region replication; async replication |
| Network partition | Split-brain risk | Quorum-based consensus (Paxos/Raft); fencing |
| Silent corruption | Wrong data returned | Checksums + scrub; self-healing |

The CAP theorem applies: during a network partition, you must choose between consistency (reject writes until partition heals) and availability (accept writes that may conflict). Most object stores choose availability + eventual consistency; databases choose consistency + availability but may sacrifice partition tolerance.
