---
id: memstor-009
title: RAID and Redundant Storage
domain: memory_and_storage
subdomain: raid
abstract: Redundant Array of Independent Disks — the levels (RAID 0–6, RAID 10, RAID-Z), their trade-offs in capacity, performance, and reliability, parity vs. mirroring, RAID controllers (hardware vs. software), and modern alternatives like erasure coding.
keywords: [RAID, RAID 0, RAID 1, RAID 5, RAID 6, RAID 10, RAID-Z, parity, mirroring, erasure coding, storage controller]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Patterson, Gibson & Katz — A Case for Redundant Arrays of Inexpensive Disks", "SNIA RAID Tutorial", "ZFS documentation"]
evidence_class: widely_accepted_practice
related: ["memstor-008", "memstor-011", "memstor-012"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/16_MEMORY_AND_STORAGE/09_raid.md
document_type: document
last_reviewed: 2026-11-25
---

# RAID and Redundant Storage

## 1. Introduction

RAID (Redundant Array of Independent Disks) combines multiple physical disks into a single logical unit to improve performance, capacity, or reliability. RAID was introduced in 1987 by Patterson, Gibson, and Katz as a way to use inexpensive disks to achieve mainframe-level reliability and performance. Today, RAID is ubiquitous in servers, NAS devices, and storage arrays, though its role is evolving as erasure coding and distributed storage become more common.

This treatise covers the RAID levels (RAID 0–6, RAID 10, RAID-Z), their trade-offs in capacity, performance, and reliability, the implementation approaches (hardware vs. software controllers), and modern alternatives like erasure coding. It builds on the flash/SSD/HDD treatise and complements the filesystem and distributed storage treatises.

## 2. RAID Levels

### 2.1 RAID 0 — Striping

RAID 0 stripes data across multiple disks without redundancy. Each disk holds a portion of each logical block (a "stripe"). RAID 0 improves performance (parallel I/O across disks) and capacity (sum of all disks) but provides no fault tolerance — a single disk failure loses all data.

**Capacity**: N × disk size.
**Performance**: N× read/write bandwidth (for sequential I/O).
**Reliability**: None.
**Use case**: Performance-critical, non-critical data (caches, scratch space).

### 2.2 RAID 1 — Mirroring

RAID 1 mirrors data across two or more disks. Every write goes to all disks; reads can be served from any disk. RAID 1 provides full redundancy — any single disk failure is tolerated — but halves capacity.

**Capacity**: disk size (for 2 disks).
**Performance**: Read ~2× (can read from both disks), write ~1× (must write to both).
**Reliability**: Survives 1 disk failure (for 2-disk), or N-1 failures (for N-disk mirror).
**Use case**: Critical data, boot volumes, databases.

### 2.3 RAID 5 — Distributed Parity

RAID 5 stripes data across N disks and distributes parity across all disks. Each stripe has one parity block computed from the data blocks (typically XOR). RAID 5 tolerates a single disk failure — the parity allows reconstruction of any single missing block.

**Capacity**: (N-1) × disk size.
**Performance**: Read ~N× (parallel reads), write ~N-1× (must compute and write parity).
**Reliability**: Survives 1 disk failure.
**Use case**: General-purpose storage, file servers.

**Rebuild**: when a disk fails, the array reads all remaining disks and recomputes the missing data. Rebuild time is ~hours to days for large arrays. During rebuild, the array is vulnerable to a second failure.

### 2.4 RAID 6 — Dual Parity

RAID 6 extends RAID 5 with a second parity block (typically using Reed-Solomon or XOR+GF(2^8)). RAID 6 tolerates two simultaneous disk failures.

**Capacity**: (N-2) × disk size.
**Performance**: Similar to RAID 5 but slightly lower write performance (two parities).
**Reliability**: Survives 2 disk failures.
**Use case**: Large arrays, high-reliability requirements.

### 2.5 RAID 10 — Mirrored Stripes

RAID 10 combines mirroring and striping: disks are first mirrored (RAID 1 pairs), then the mirrors are striped (RAID 0). RAID 10 provides both redundancy and performance.

**Capacity**: (N/2) × disk size (for N disks).
**Performance**: Read ~N×, write ~N/2× (must write to both mirrors).
**Reliability**: Survives 1 disk failure per mirror (can survive up to N/2 failures if in different mirrors).
**Use case**: High-performance, high-reliability (databases, VMs).

### 2.6 RAID-Z and RAID-Z2/Z3

RAID-Z is ZFS's software RAID implementation. Unlike traditional RAID, RAID-Z uses variable-width parity (1, 2, or 3 parity blocks depending on the array size) and dynamic stripe width. RAID-Z2 and RAID-Z3 use double and triple parity, tolerating 2 and 3 disk failures respectively.

**Capacity**: (N-P) × disk size, where P is parity blocks (1–3).
**Performance**: Similar to RAID 5/6 but with better small-write performance (no read-modify-write for partial stripes).
**Reliability**: Survives P disk failures.
**Use case**: ZFS storage pools, NAS devices.

## 3. RAID Implementation

### 3.1 Hardware RAID

Hardware RAID uses a dedicated RAID controller (PCIe card or integrated in the storage array). The controller handles all RAID operations (striping, parity, rebuild) in hardware or firmware. The host sees a single logical disk.

**Advantages**: offloads CPU, consistent performance, hot-swappable.
**Disadvantages**: expensive, vendor lock-in, controller failure can lose the array, limited flexibility.

### 3.2 Software RAID

Software RAID uses the OS to manage RAID. Linux's `mdadm` and `dm-raid` are common implementations. The OS handles striping, parity, and rebuild in software.

**Advantages**: free, flexible, portable, no vendor lock-in.
**Disadvantages**: consumes CPU, performance varies with workload, requires OS support.

### 3.3 Firmware RAID (Fake RAID)

Some motherboards offer "firmware RAID" — a BIOS-level RAID that's actually software RAID with a thin firmware layer. It's often poorly implemented and not recommended for production.

## 4. RAID Performance and Reliability

### 4.1 Performance analysis

RAID performance depends on the workload:

- **Sequential I/O**: RAID 0 and RAID 10 provide near-linear scaling. RAID 5/6 provide good read performance but write performance is limited by parity computation.
- **Random I/O**: RAID 10 provides good performance (parallel reads/writes). RAID 5/6 suffer from write penalty (must read old data and parity, compute new parity, write all).
- **Small writes**: RAID 5/6 have a write penalty of 4× (read data, read parity, write data, write parity) for partial-stripe writes. RAID-Z avoids this with variable-width stripes.

### 4.2 Reliability analysis

RAID reliability is measured by **MTTDL (Mean Time To Data Loss)** — the expected time before data is lost. MTTDL depends on:
- Disk failure rate (AFR — Annual Failure Rate).
- Rebuild time (how long to reconstruct a failed disk).
- Number of disks (larger arrays have higher failure probability).
- RAID level (more parity = higher reliability but lower capacity).

RAID 5's MTTDL decreases as array size increases (more disks = higher failure probability during rebuild). RAID 6/RAID-Z2/Z3 maintain reliability for larger arrays.

## 5. Modern Alternatives

### 5.1 Erasure coding

Erasure coding (e.g., Reed-Solomon) is used in distributed storage systems (Ceph, HDFS, object storage) to provide redundancy with lower overhead than RAID. For example, a 10+4 erasure-coded system can tolerate 4 disk failures with only 40% overhead (vs. RAID 6's 2-disk tolerance with similar overhead). Erasure coding is more flexible and scalable than RAID.

### 5.2 Distributed storage

Modern storage systems (Ceph, GlusterFS, HDFS) use distributed storage with erasure coding or replication across nodes. This provides better scalability and fault tolerance than traditional RAID, which is limited to a single storage array.

### 5.3 Object storage

Object storage (S3, Swift, Ceph RGW) uses erasure coding and distributed replication for durability. It's the dominant storage model for cloud and large-scale systems.

## 6. Best Practices

### 6.1 Monitoring

RAID arrays must be monitored for disk health (SMART data), rebuild status, and performance. Tools like `mdadm --detail`, `smartctl`, and storage array management software provide this.

### 6.2 Backup

RAID is not a backup — it protects against disk failure but not against data corruption, deletion, or disaster. Regular backups are essential.

### 6.3 Spare disks

Hot spares (standby disks) can automatically replace failed disks, reducing downtime. Cold spares are kept offline and manually installed.

## 7. RAID-Z Deep Dive: Parity Without the RMW Penalty

RAID-Z (ZFS) and its dual/triple parity variants (RAID-Z2/Z3) differ from RAID-5 in a crucial way: they compute parity over **variable-sized blocks** rather than fixed stripes, and they use a technique called **RAID-Z expansion** to avoid the read-modify-write penalty on partial-stripe writes.

### 7.1 RAID-Z expansion

When a write doesn't cover a full stripe, RAID-5 must read the old data and old parity to compute new parity (read-modify-write). RAID-Z instead "expands" the write: it reads the *portions* of the block being overwritten plus the corresponding portions of parity, computes new parity for just those portions, and writes back. For a small write to a large block, this still requires reading the untouched portions' parity contributions — but ZFS's checksummed, variable-block design means the "portions" are often just a few sectors, not entire stripes.

The key insight: RAID-Z trades the fixed-stripe simplicity of RAID-5 for flexibility. A 128 KB record in RAID-5 across 8 disks uses 16 KB per disk; in RAID-Z, the record can span disks unevenly, and parity is computed over the actual data distribution. This eliminates RAID-5's write hole (a crash mid-stripe-write leaving parity inconsistent) because ZFS's copy-on-write transaction group commits either the whole block or none of it — parity is recomputed atomically as part of the transaction.

### 7.2 Rebuild time math

RAID rebuild time is the Achilles' heel of large arrays. Consider a 24-bay RAID-6 array of 16 TB drives: total capacity ~336 TB (24×16 TB minus parity). Rebuilding a failed 16 TB drive requires reading ~336 TB from the surviving drives and writing 16 TB to the replacement. At an aggregate read throughput of ~2 GB/s (typical for a RAID controller or ZFS pool with many drives), the read phase alone takes ~48 hours. During those 48 hours, the array is degraded — one more failure kills it. This is why RAID-6 (dual parity) is the minimum for large arrays: it tolerates two simultaneous failures, covering the rebuild window.

ZFS mitigates rebuild stress with **resilvering** — rebuilding only the used portions of a drive rather than the full capacity — and with **draid** (distributed spare) which distributes spare capacity across all drives so rebuilds are faster and spares are always hot.

## 8. mdadm and ZFS in Practice

### 8.1 mdadm commands

Linux's `mdadm` is the standard software RAID tool:

```bash
# Create a RAID-6 array from 8 drives
mdadm --create /dev/md0 --level=6 --raid-devices=8 /dev/sd[a-h]

# Check status
cat /proc/mdstat
mdadm --detail /dev/md0

# Add a spare
mdadm --add /dev/md0 /dev/sdi
mdadm --manage /dev/md0 --replace /dev/sdf /dev/sdi

# Monitor
watch cat /proc/mdstat
```

`/proc/mdstat` shows array state, sync progress, and per-drive status. A degraded array shows `[UUUUUU_]` (one drive missing); a rebuilding array shows `[====>....]` progress.

### 8.2 ZFS pool commands

```bash
# Create a RAID-Z2 pool
zpool create tank raidz2 sda sdb sdc sdd sde sdf

# Check status
zpool status tank

# Scrub (verify checksums)
zpool scrub tank

# Add a hot spare
zpool add tank spare sdz
```

ZFS's `zpool status` shows per-vdev health, scan progress, and error counts. `zpool scrub` reads every block and verifies checksums — essential for detecting bit rot before it causes data loss.

## 9. Failure Scenarios and Recovery

### 9.1 Single drive failure

The most common event. RAID-5/6/ZFS detect the failure via SMART or I/O errors, mark the drive offline, and start rebuild. During rebuild, performance degrades (the array reads all surviving drives to reconstruct the missing one). With RAID-6 or RAID-Z2, a second failure during rebuild is survivable; with RAID-5, it's fatal.

### 9.2 Multiple simultaneous failures

RAID-0 has no redundancy — any failure is data loss. RAID-1 survives one failure per mirror. RAID-5 survives one. RAID-6/Z2 survive two. Beyond that, you're in restore-from-backup territory. The probability of two failures in the rebuild window is why large arrays need RAID-6 minimum and why backups are non-negotiable.

### 9.3 Silent data corruption

A drive can return wrong data without error (bit rot, firmware bug). RAID parity can't detect this — it only detects missing data, not incorrect data. ZFS's checksums catch it: every block has a checksum, and a scrub compares stored vs. computed. If a drive returns corrupted data but the checksum fails, ZFS knows which copy is good (from another drive or parity) and self-heals. This is ZFS's killer feature over hardware RAID, which has no checksums and will happily write corrupted data to all mirrors.

## 10. Exercises

1. **RAID capacity calculation.** Given 12× 8 TB drives, compute usable capacity for RAID-0, 1, 5, 6, 10, and RAID-Z2. Which gives the best capacity/drive for a backup target needing 60 TB?

2. **Rebuild time estimation.** A 16-bay RAID-6 array of 12 TB drives loses one drive. Estimate rebuild time at 1.5 GB/s aggregate read throughput and 500 MB/s write. During the rebuild, what's the probability of a second failure if drive AFR is 2%?

3. **RAID-Z expansion simulation.** Write a simulator that models RAID-5 vs. RAID-Z for a workload of mixed-size writes (4 KB, 128 KB, 1 MB). Count read-modify-write operations for each and explain why RAID-Z wins on small writes.

4. **mdadm degraded-array drill.** In a VM, create a 4-drive RAID-6 array, fail one drive (`mdadm --fail`), observe `/proc/mdstat`, then replace and rebuild. Time the rebuild and measure I/O performance before/during/after.

5. **ZFS scrub scheduling.** Write a cron/systemd timer that runs `zpool scrub` weekly during off-peak hours. Explain how to monitor scrub progress and what to do if errors are found (`zpool status -v` for details, `zpool clear` after repair).

6. **Parity computation walkthrough.** For RAID-5 with 4 drives, compute parity for a stripe write of blocks A=0xAA, B=0xBB, C=0xCC, D=0xDD (XOR). Then simulate drive B failing: reconstruct B from A⊕C⊕D⊕P. Explain why XOR is used and what RAID-6 adds (P and Q, typically Reed-Solomon).

7. **RAID-10 vs. RAID-6 trade-off.** For a 24-bay array of 16 TB drives, compare RAID-10 (12 mirrors striped) vs. RAID-6 (22 data + 2 parity). Compute capacity, fault tolerance, and rebuild time for each. Which would you choose for a database needing 150 TB and maximum availability?

8. **Hot-spare strategy.** Compare global hot spares (any drive can replace any failure) vs. dedicated hot spares (one per shelf/zone). For a 48-bay array with 4% AFR, estimate the probability of running out of spares during a correlated failure event (e.g., power surge taking out 3 drives).

## 11. Conclusion

RAID provides a cost-effective way to improve storage reliability and performance by combining multiple disks. The choice of RAID level depends on the workload (capacity vs. performance vs. reliability) and the array size. While RAID remains widely used, erasure coding and distributed storage are becoming dominant in large-scale systems. Understanding RAID is essential for storage system design and administration.

## 12. Parity Computation: XOR, Reed-Solomon, and the Write Hole

RAID parity exists to reconstruct lost data. The simplest parity is XOR (used in RAID-5): each stripe has data blocks D1…Dn and one parity block P = D1 ⊕ D2 ⊕ … ⊕ Dn. If any one block is lost, it can be reconstructed because XOR is its own inverse: Di = P ⊕ (D1 ⊕ … ⊕ Di-1 ⊕ Di+1 ⊕ … ⊕ Dn).

RAID-6 needs *two* independent parities. The first is the same XOR parity P. The second, Q, is computed over GF(2^8) — each byte of each data block is treated as an element of the Galois field, multiplied by a distinct coefficient, and summed. This gives MDS (maximum distance separable) properties: any two blocks can be reconstructed from the remaining n blocks. Reed-Solomon codes generalize this to arbitrary k+m: k data shards + m parity shards, any k of which reconstruct the data.

The **write hole** is RAID-5/6's most infamous bug: a crash between writing data blocks and writing parity blocks leaves the stripe inconsistent — the parity no longer matches the data, and a subsequent disk failure produces corrupted reconstruction. Hardware RAID controllers mitigate with battery-backed write caches (BBWC) that make stripe writes atomic; ZFS avoids it entirely because its copy-on-write transaction groups commit either the whole stripe or none of it — parity is recomputed atomically within the transaction.

### 12.1 Write penalty math

For RAID-5 with a full-stripe write (all data blocks in the stripe written), the write cost is N data writes + 1 parity write = N+1 writes for N blocks of useful data — a penalty of (N+1)/N ≈ 1. For a *partial-stripe* write (one block of an N-block stripe), the controller must read the old data block, read the old parity, compute new parity, write new data, write new parity = 2 reads + 2 writes for 1 block of useful data — a 4× penalty. This is why RAID-5/6 random write performance is poor, and why RAID-Z's variable-width stripes and full-stripe-write coalescing matter.

## 13. Erasure Coding vs. RAID: When to Use Which

| Property | RAID-6 | Erasure coding (10+4) |
|---|---|---|
| Fault tolerance | 2 disk failures | 4 shard failures |
| Storage overhead | 2/N (e.g., 25% for 8 disks) | m/(k+m) (40% for 10+4) |
| Rebuild complexity | Read all surviving disks | Read k shards, decode |
| Min failure domain | Single array | Distributed nodes |
| Write amplification | Parity computation | Encoding + shard placement |
| Best for | Single storage array | Distributed/object storage |

Erasure coding wins on storage efficiency at scale: 10+4 uses 40% overhead vs. RAID-6's ~25% for 8 disks, but tolerates 4 failures vs. 2 — and it works across *nodes*, not just disks, so a node failure doesn't lose a whole stripe. The cost is CPU overhead (Reed-Solomon encoding is expensive) and higher latency for small writes (must gather k shards). This is why S3 uses replication for small objects and erasure coding for large ones — the encoding cost amortizes over object size.

## 14. Hardware RAID Controller Internals

A hardware RAID controller is a dedicated processor (often an I/O processor like an LSI/Broadcom ROC or an Avago/PMC design) that sits between the host bus (PCIe/SAS) and the disk backplane. It contains:

- **ROC (RAID-on-Chip)**: the main processor running the RAID firmware — handles mapping, parity, rebuild, and the cache algorithms.
- **SRAM/DRAM cache**: 512 MB–4 GB of onboard memory for write coalescing, read caching, and BBWC. The cache is critical for RAID-5/6 write performance — it absorbs small writes and batches them into full-stripe writes, avoiding the 4× penalty.
- **BBWC (battery-backed write cache)**: capacitors hold enough charge to flush the cache to disk on power loss. Without it, a power failure mid-write can corrupt the array (the write hole at the hardware level).
- **Drive PHYs**: SAS/SATA PHYs connecting to each disk, handling the physical protocol.

The controller presents a single logical volume (or several) to the host via a virtual disk (VD). The host sees a standard block device; all RAID complexity is hidden. This is why hardware RAID is fast (dedicated processor, no host CPU overhead) but inflexible (proprietary format, controller lock-in, cache is a single point of failure if not redundant).

### 14.1 Cache algorithms

The controller's cache uses algorithms like:
- **Write-back with BBWC**: writes go to cache, acknowledged immediately; cache flushes to disk lazily. Fast but requires BBWC for safety.
- **Write-through**: writes go to cache and disk simultaneously. Slower but no BBWC needed.
- **Read-ahead**: prefetches data likely to be read next (sequential detection).
- **Cache partitioning**: dedicates portions of cache to reads vs. writes.

## 15. RAID in the ZFS/Btrfs Era

Modern filesystems have absorbed RAID functionality, blurring the line between "RAID" and "filesystem":

- **ZFS** integrates RAID-Z at the filesystem level with checksums, snapshots, and self-healing — a failed disk's data is reconstructed from parity *and* verified against checksums, catching silent corruption that hardware RAID would miss.
- **Btrfs** offers RAID-0/1/10 (RAID-5/6 still experimental) with similar CoW benefits.
- **mdadm/dm-raid** provides software RAID for Linux without filesystem integration — simpler but lacks checksums and self-healing.

The trend is toward *software-defined* RAID integrated with the filesystem, because checksums + parity + snapshots together provide integrity that hardware RAID can't match. Hardware RAID survives in appliances and legacy systems where the controller's performance and simplicity justify the lock-in.
