---
id: memstor-013
title: Deduplication, Compression, and Backup/Recovery
domain: memory_and_storage
subdomain: data_management
abstract: Techniques for reducing storage footprint and protecting data — deduplication, compression, thin provisioning, snapshots, backup strategies (full/incremental/differential), recovery procedures, and the trade-offs between space savings and performance.
keywords: [deduplication, compression, thin provisioning, snapshot, backup, recovery, incremental backup, differential backup, data reduction]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["SNIA Data Protection and Data Deduplication", "ZFS documentation", "Veeam/Commvault backup documentation", "Microsoft Data Deduplication documentation"]
evidence_class: widely_accepted_practice
related: ["memstor-010", "memstor-012", "memstor-014"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/16_MEMORY_AND_STORAGE/13_deduplication_compression_and_backup.md
document_type: document
last_reviewed: 2026-11-25
---

# Deduplication, Compression, and Backup/Recovery


## 1. Introduction

Data reduction techniques — deduplication, compression, and thin provisioning — reduce storage footprint by eliminating redundancy and compressing data. Backup and recovery protect against data loss by creating copies that can be restored after failure. These techniques are essential for managing storage costs and ensuring business continuity.

This treatise covers deduplication (block-level, file-level, global), compression (transparent, application-level), thin provisioning (overcommitment), snapshots (point-in-time copies), and backup/recovery strategies (full, incremental, differential, continuous). It builds on the filesystem and reliability treatises and complements the performance engineering treatise.

## 2. Deduplication

### 2.1 What is deduplication?

Deduplication eliminates duplicate data by storing only one copy and referencing it multiple times. For example, if 100 users have the same file, deduplication stores it once and creates 100 references. This can reduce storage usage by 10–50× for workloads with high duplication (backups, virtual machines, file servers).

### 2.2 Deduplication levels

**Block-level deduplication**: splits data into blocks (fixed or variable size) and deduplicates at the block level. Most effective but complex. Used by ZFS, Data Domain, and backup software.

**File-level deduplication**: deduplicates entire files. Simpler but less effective (misses partial duplicates). Used by some NAS devices.

**Global deduplication**: deduplicates across all data sources (vs. per-volume or per-application). More effective but requires centralized index.

### 2.3 Deduplication architecture

**Inline deduplication**: deduplicates data as it's written. Reduces storage immediately but adds latency to writes.

**Post-process deduplication**: deduplicates data after it's written. Doesn't affect write performance but delays space savings.

**Index**: deduplication requires an index mapping data blocks to their stored location. The index can be in memory (fast but limited size) or on disk (slow but scalable).

### 2.4 Deduplication trade-offs

**Pros**: massive space savings, reduced backup storage, faster backups.
**Cons**: CPU overhead, index memory requirements, performance impact on writes, complexity.

## 3. Compression

### 3.1 What is compression?

Compression reduces data size by encoding it more efficiently. Lossless compression preserves all data; lossy compression discards some data (e.g., JPEG, MP3).

### 3.2 Compression types

**Transparent compression**: filesystem compresses data transparently (ZFS, Btrfs, APFS). User doesn't need to know data is compressed.

**Application-level compression**: application compresses data before writing (e.g., gzip, zip). User controls compression.

**Compression algorithms**: LZ4 (fast, low compression), ZSTD (balanced), LZMA (high compression, slow), ZLIB (legacy).

### 3.3 Compression trade-offs

**Pros**: reduces storage usage, reduces network bandwidth, faster backups.
**Cons**: CPU overhead, may not compress already-compressed data, can hurt performance for small files.

## 4. Thin Provisioning

### 4.1 What is thin provisioning?

Thin provisioning allocates storage on demand rather than upfront. A thin-provisioned volume can be larger than the physical storage, with space allocated as data is written. This allows overcommitment (e.g., 10 TB of thin volumes on 5 TB of physical storage).

### 4.2 Benefits

**Space savings**: only allocate what's used. For workloads with sparse data (databases, VMs), this can save 50–90% of storage.

**Flexibility**: volumes can be resized without moving data.

**Cost**: pay for what you use, not what you provision.

### 4.3 Risks

**Overcommitment**: if all thin volumes fill up, the system runs out of space. Monitoring is essential.

**Performance**: thin provisioning adds overhead (must check space before write).

## 5. Snapshots

### 5.1 What are snapshots?

Snapshots are point-in-time copies of data or filesystems. They use copy-on-write or hard links to avoid copying all data. Snapshots are used for backups, versioning, and fast recovery.

### 5.2 Snapshot types

**Filesystem snapshots**: snapshot a filesystem or volume (ZFS, Btrfs, APFS, LVM). Fast and space-efficient.

**Application snapshots**: snapshot an application's data (databases, VMs). Consistent snapshots require application cooperation.

**Array snapshots**: snapshot at the storage array level (NetApp, EMC). Fast but may not be application-consistent.

### 5.3 Snapshot retention

Snapshots consume space as data changes (CoW blocks accumulate). Retention policies determine how long to keep snapshots. Common policies: keep last N snapshots, keep snapshots for X days, keep daily/weekly/monthly.

## 6. Backup and Recovery

### 6.1 Backup strategies

**Full backup**: copy all data. Simple, provides complete restore point, but slow and storage-intensive.

**Incremental backup**: copy only data changed since last backup. Fast but requires full backup chain for restore.

**Differential backup**: copy all data changed since last full backup. Faster than full, slower than incremental, but easier to restore.

**Continuous backup**: real-time replication to backup site. Fastest recovery but highest cost.

### 6.2 Backup architectures

**Backup server**: dedicated server that manages backups. Centralized control but single point of failure.

**Agent-based**: agents on each system send data to backup server. Flexible but requires agent deployment.

**Image-based**: backup entire system image (disk, OS, applications). Fast restore but large backups.

**File-based**: backup individual files. Granular but slower for large datasets.

### 6.3 Recovery procedures

**Restore**: copy data from backup to production. Can be full restore, file-level restore, or point-in-time restore.

**Disaster recovery**: restore from off-site backup after disaster. Requires replication or backup to remote site.

**Bare-metal recovery**: restore entire system from scratch. Requires bootable media and configuration.

## 7. Best Practices

### 7.1 Data reduction

Use deduplication and compression for backup storage. Use thin provisioning for virtualized environments. Monitor space usage to avoid overcommitment.

### 7.2 Backup

Follow 3-2-1 rule: 3 copies, 2 different media, 1 off-site. Test restores regularly. Automate backups.

### 7.3 Snapshots

Use snapshots for fast recovery and versioning. Monitor snapshot space usage. Define retention policies.

### 7.4 Recovery testing

Test recovery procedures regularly. Verify that backups are restorable. Document recovery procedures.

## 8. Conclusion

Data reduction techniques — deduplication, compression, thin provisioning — reduce storage costs and improve efficiency. Backup and recovery protect against data loss and enable business continuity. Understanding these techniques is essential for storage management, cost optimization, and disaster recovery planning.

## 9. Deduplication Internals: Chunking, Indexing, and the Dedupe Ratio

Deduplication's effectiveness depends on three factors:

### 9.1 Chunking strategy

Data must be divided into chunks before deduplication. Two approaches:

- **Fixed-size chunking**: split data into equal-size blocks (e.g., 4 KB, 64 KB). Simple and fast but misses duplicates that span chunk boundaries or have shifted alignment.
- **Content-defined chunking (CDC)**: use a rolling hash (e.g., Rabin fingerprint) to find chunk boundaries based on content, not position. Chunks average a target size (e.g., 8 KB) but vary. CDC finds duplicates even when data is inserted/deleted, making it far more effective for real-world data.

CDC is what modern dedup systems use (ZFS, Data Domain, backup software). The rolling hash scans the data stream; when the hash hits a boundary pattern, a chunk boundary is declared. This makes chunk boundaries content-dependent, so identical data produces identical chunks regardless of position.

### 9.2 The dedupe index

The index maps chunk hashes → storage locations. It's the most memory-intensive part of dedup:

- **In-memory index**: fast lookups but limited by RAM. For 1 PB of deduplicated data with 8 KB chunks, that's ~134M chunks × ~50 bytes/entry = ~6.7 GB of index — feasible but significant.
- **On-disk index**: scalable but slower. Requires caching hot entries in memory.
- **Distributed index**: for large-scale systems, the index is sharded across nodes.

ZFS's dedup is notorious for memory hunger — it recommends 5–10 GB RAM per TB of deduplicated storage. This is why dedup is often disabled by default and only enabled for specific datasets.

### 9.3 Dedupe ratio

The dedupe ratio = logical data size / physical data size. Typical ratios:

- **VM images**: 10–30× (many VMs share OS files, libraries)
- **Backups**: 5–20× (incremental backups share unchanged data)
- **File servers**: 2–10× (duplicate documents, media)
- **Databases**: 1.5–3× (some duplicate pages, indexes)
- **Already-compressed data**: ~1× (no dedup possible)

The ratio depends on workload — dedup is most effective for data with high redundancy (VMs, backups) and least effective for already-compressed or encrypted data.

## 10. Compression Algorithms Compared

| Algorithm | Speed | Ratio | Use case |
|---|---|---|---|
| LZ4 | Very fast (~500 MB/s) | Low (1.5–2×) | Real-time, low latency |
| ZSTD | Fast (~200 MB/s) | Medium (2–3×) | Balanced, general purpose |
| ZLIB | Moderate (~100 MB/s) | Medium (2–3×) | Legacy, compatibility |
| LZMA | Slow (~20 MB/s) | High (3–5×) | Archives, max compression |
| Bzip2 | Slow (~10 MB/s) | High (3–4×) | Legacy archives |

**Transparent compression** (filesystem-level) compresses data as it's written, decompressing on read. ZFS supports lz4 (default), zstd, lzo, and gzip. Btrfs supports zstd, lzo, zlib. APFS uses LZVN (Apple's variant). The compression is per-block or per-file — ZFS compresses each block independently, so partial reads only decompress the needed blocks.

**Compression trade-offs**:
- **CPU overhead**: compression consumes CPU cycles. For already-compressed data (JPEG, MP4, ZIP), compression wastes CPU with no benefit — filesystems detect this and store uncompressed.
- **Latency**: decompression adds latency to reads. For latency-sensitive workloads, lz4 is preferred; for capacity, zstd/lzma.
- **Write amplification**: compressed data may not align to block boundaries, requiring partial-block writes. ZFS handles this by compressing before encryption and checksumming.

## 11. Thin Provisioning and Overcommitment Math

Thin provisioning allocates storage on demand. The math:

- **Provisioned capacity**: sum of all thin volume sizes (what users see).
- **Physical capacity**: actual storage available.
- **Overcommitment ratio**: provisioned / physical.

For example: 10 TB of thin volumes on 5 TB of physical storage = 2:1 overcommitment. This works if actual usage is <50% — common for sparse workloads (databases with empty space, VMs with unallocated disks).

**Risks**:
- **Out-of-space**: if all volumes fill, writes fail. Monitoring is essential.
- **Performance**: thin provisioning adds overhead — every write must check available space and update allocation maps.
- **Fragmentation**: sparse allocation can fragment physical storage over time.

**Monitoring**: track actual usage vs. provisioned capacity. Set alerts at 80% physical usage. For critical workloads, maintain headroom (don't exceed 2:1 overcommitment without careful monitoring).

## 12. Backup Strategy Mathematics: RPO, RTO, and the 3-2-1 Rule

### 12.1 RPO and RTO

- **RPO (Recovery Point Objective)**: maximum acceptable data loss measured in time. RPO = 0 means no data loss (synchronous replication); RPO = 24 hours means up to a day's data can be lost.
- **RTO (Recovery Time Objective)**: maximum acceptable downtime. RTO = 1 hour means the system must be restored within an hour.

These drive backup strategy:
- **Low RPO** (minutes): continuous replication, synchronous backups, or PMEM with eADR.
- **High RPO** (hours/days): daily incremental backups, snapshots.
- **Low RTO** (minutes): hot standby, synchronous replication, fast storage.
- **High RTO** (hours/days): tape backups, offline archives.

### 12.2 The 3-2-1 rule

- **3 copies**: production + backup + archive (or off-site).
- **2 different media**: disk + tape, or disk + cloud.
- **1 off-site**: geographic separation for disaster recovery.

This protects against device failure (copy 2), media failure (copy 3), and disaster (off-site copy).

### 12.3 Backup types and their math

| Type | Frequency | Storage | Restore time | RPO |
|---|---|---|---|---|
| Full | Weekly | 100% each time | Fastest | Up to 1 week |
| Differential | Daily | Full + daily changes | Medium | Up to 1 day |
| Incremental | Hourly | Only changes since last | Slowest (chain) | Up to 1 hour |
| Continuous | Real-time | All changes | Fastest | ~0 |

For a 10 TB dataset with 5% daily change:
- Full backup weekly: 10 TB × 4 = 40 TB/month
- Daily incremental: 10 TB + (0.5 TB × 30) = 25 TB/month
- Hourly incremental: 10 TB + (0.02 TB × 720) = 24.4 TB/month

Incremental is most storage-efficient but requires the full backup chain for restore. Differential is a middle ground — faster restore (only need last full + last differential) but more storage.

## 13. Snapshot Mechanics and Retention Cost

Snapshots use CoW to avoid copying data. The cost model:

- **Initial snapshot**: ~0 cost (just references existing blocks).
- **Subsequent changes**: each modified block creates a new copy; old blocks are kept alive by the snapshot.
- **Snapshot retention**: snapshots consume space as data changes. A snapshot of a 1 TB filesystem with 10 GB of daily changes costs ~10 GB/day until deleted.

**Retention policies**:
- **Keep last N**: retain N most recent snapshots (e.g., last 7 daily).
- **Keep for X days**: retain snapshots younger than X days.
- **Grandfather-father-son (GFS)**: daily for 7 days, weekly for 4 weeks, monthly for 12 months.

**Snapshot vs. backup**: snapshots are fast and space-efficient but live on the same storage — they protect against accidental deletion but not against device failure or disaster. Backups are slower and more expensive but provide geographic separation and independent recovery.

## 14. Recovery Procedures and Bare-Metal Restore

### 14.1 Recovery types

- **File-level restore**: restore individual files from backup. Fast but requires backup software.
- **Volume restore**: restore entire filesystem/volume. Faster for large datasets.
- **Bare-metal restore**: restore entire system from scratch — OS, applications, data. Requires bootable media and configuration.
- **Point-in-time restore**: restore to a specific timestamp using snapshots or transaction logs.

### 14.2 Bare-metal recovery steps

1. **Boot from recovery media**: USB drive or PXE boot with recovery image.
2. **Identify backup**: locate the backup containing the system image.
3. **Restore image**: write the image to disk (can take hours for large systems).
4. **Configure**: restore network config, users, applications.
5. **Verify**: test that the system boots and applications work.
6. **Cut over**: redirect traffic to restored system.

**Testing**: recovery procedures must be tested regularly — an untested backup is not a backup. Schedule quarterly recovery drills to verify backups are restorable and recovery procedures work.

### 14.3 Disaster recovery tiers

| Tier | RTO | RPO | Cost | Use case |
|---|---|---|---|---|
| Backup only | Days | Days | Low | Non-critical systems |
| Pilot light | Hours | Hours | Medium | Warm standby |
| Warm standby | Minutes | Minutes | High | Critical systems |
| Active-active | ~0 | ~0 | Very high | Mission-critical |

The tier depends on business requirements — RTO/RTO drive the architecture and cost.

## 15. Deduplication vs. Compression: When to Use Which

These techniques solve different problems and are often combined:

| Technique | What it removes | Best for | Limitation |
|---|---|---|---|
| Deduplication | Exact duplicate blocks | VM images, backups, file servers | High RAM for index, no help for unique data |
| Compression | Redundancy within data | Text, logs, databases | CPU overhead, can't compress already-compressed data |
| Thin provisioning | Unused allocated space | Sparse files, VMs, databases | Doesn't reduce actual data, only allocation |

**Order of operations**: dedup first (removes exact duplicates), then compression (compresses remaining unique data). Compressing before dedup would prevent dedup from finding duplicates (compressed data looks different even if original was identical).

**Combination**: ZFS supports both dedup and compression simultaneously — dedup at the block level, compression per-block. Btrfs supports compression but not dedup (relies on snapshots + RAID for space savings). Backup software often combines dedup + compression for maximum space savings.

## 16. Thin Provisioning vs. Deduplication: The Overcommitment Trap

Thin provisioning and deduplication both save space but in different ways:

- **Thin provisioning**: allocates storage on demand — a 1 TB volume might only use 100 GB physically. Saves space for sparse data.
- **Deduplication**: stores unique data once — 10 identical 1 GB files use 1 GB physically. Saves space for duplicate data.

**The trap**: combining them can hide overcommitment. A thin-provisioned volume with dedup might show 10 TB provisioned but only 500 GB physical — until the dedup ratio drops (data becomes unique) or the thin volume fills, causing sudden out-of-space. Monitoring must track *actual* physical usage, not logical provisioned size.

**Best practice**: use thin provisioning for capacity planning (pay for what you use), dedup for workloads with known high duplication (VMs, backups). Don't rely on dedup for capacity planning — it's a bonus, not a guarantee.

## 17. Backup Window and Change Rate Analysis

Backup duration depends on change rate and bandwidth:

- **Full backup time** = data size / backup bandwidth. For 10 TB at 500 MB/s: ~5.5 hours.
- **Incremental backup time** = changed data / backup bandwidth. For 5% daily change on 10 TB: ~500 GB / 500 MB/s = ~17 minutes.
- **Backup window**: the time available for backups (typically overnight). If full backup takes 5.5 hours and window is 8 hours, weekly fulls are feasible. If data grows to 20 TB, full backup takes 11 hours — exceeds window, requiring incremental-forever or faster backup.

**Change rate** is the key variable: if daily change exceeds the backup window's capacity, backups fall behind. Monitor change rate and adjust strategy (more frequent incrementals, faster backup hardware, or dedup to reduce backup size).

## 18. Exercises (continued)

1. **Dedupe ratio estimation.** Given a file server with 50 TB of data, estimate the dedupe ratio for (a) user documents, (b) VM images, (c) media files. Explain why the ratios differ.

2. **Compression algorithm selection.** Benchmark lz4, zstd, and lzma on a 10 GB dataset of mixed file types (text, logs, databases, media). Plot compression ratio vs. speed and recommend an algorithm for a backup system.

3. **Thin provisioning capacity planning.** Given 20 TB of thin-provisioned volumes with expected 30% average usage, calculate the physical storage needed. Determine the overcommitment ratio and the risk if usage grows to 60%.

4. **Backup strategy optimization.** For a 50 TB database with 10% daily change, design a backup strategy that meets RPO=1 hour and RTO=4 hours. Calculate storage requirements for full + incremental vs. continuous replication.

5. **Snapshot retention cost.** Given a 1 TB filesystem with 5 GB/day change rate, calculate the storage cost of keeping 30 daily snapshots vs. 12 monthly snapshots. Recommend a retention policy.

6. **Recovery time objective test.** Simulate a bare-metal restore of a 2 TB system. Measure actual restore time and compare with the RTO. Identify bottlenecks (disk speed, network, configuration).

7. **Deduplication index sizing.** For 100 TB of deduplicated data with 8 KB average chunk size, calculate the index size needed. Determine if it fits in memory or requires disk-based indexing.

## 19. Further Reading

- **SNIA Data Protection and Data Deduplication**: dedup techniques, backup strategies.
- **ZFS documentation**: dedup, compression, snapshots.
- **Veeam/Commvault documentation**: backup best practices, RPO/RTO.
- **"Backup and Recovery"** (Preston): comprehensive backup guide.
- **NIST SP 800-34**: contingency planning and disaster recovery.
