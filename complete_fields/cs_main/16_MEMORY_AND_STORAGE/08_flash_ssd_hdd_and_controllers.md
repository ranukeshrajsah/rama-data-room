---
id: memstor-008
title: Flash, SSDs, HDDs, and Storage Controllers
domain: memory_and_storage
subdomain: secondary_storage
abstract: The technologies and controllers behind secondary storage — NAND flash physics and SSD controllers, hard disk drives and their mechanics, NVMe/SATA interfaces, and the firmware algorithms (FTL, wear leveling, garbage collection, ECC) that make flash reliable and fast.
keywords: [SSD, NAND flash, HDD, NVMe, SATA, FTL, wear leveling, garbage collection, ECC, page, block, SLC, MLC, TLC, QLC]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Micheloni et al., Inside NAND Flash Memories", "NAND Flash Technical Guide", "SNIA SSD Programming Model", "JEDEC JESD218 NVMe specification"]
evidence_class: widely_accepted_practice
related: ["memstor-001", "memstor-009", "memstor-012", "memstor-015"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/16_MEMORY_AND_STORAGE/08_flash_ssd_hdd_and_controllers.md
document_type: document
last_reviewed: 2026-11-25
---

# Flash, SSDs, HDDs, and Storage Controllers

## 1. Introduction

Secondary storage — the bottom of the memory hierarchy — is dominated by two technologies: NAND flash (in SSDs) and magnetic hard disk drives (HDDs). SSDs offer low latency and high IOPS but limited endurance and higher cost per GB; HDDs offer high capacity and low cost but high latency and low IOPS. Both are accessed through storage controllers that translate host requests into device-specific operations, manage reliability (ECC, wear leveling, bad block management), and optimize performance.

This treatise covers the physics and organization of NAND flash and HDDs, the controllers that manage them (SSD controllers with FTL, HDD controllers with servo and read/write channels), the interfaces that connect them to the host (NVMe, SATA, SAS), and the firmware algorithms that make flash reliable and performant. It builds on the memory hierarchy treatise and complements the RAID and filesystem treatises.

## 2. NAND Flash

### 2.1 Cell physics

NAND flash stores data as charge trapped in a floating gate (or charge trap layer) within a transistor. The cell has three terminals: source, drain, and control gate. The floating gate is isolated by oxide layers; electrons are injected (program) or removed (erase) by applying high voltages to the control gate.

**SLC (Single-Level Cell)**: one bit per cell, two voltage states. Highest endurance (~100K P/E cycles), fastest, most expensive.
**MLC (Multi-Level Cell)**: two bits per cell, four voltage states. Moderate endurance (~10K cycles).
**TLC (Triple-Level Cell)**: three bits per cell, eight voltage states. Lower endurance (~1K–3K cycles), higher density.
**QLC (Quad-Level Cell)**: four bits per cell, sixteen voltage states. Lowest endurance (~500–1K cycles), highest density.

Modern consumer SSDs use TLC or QLC; enterprise SSDs use SLC or MLC (or PLC — penta-level cell). The trade-off is density vs. endurance vs. speed.

### 2.2 Organization: pages, blocks, planes

NAND flash is organized hierarchically:

- **Cell**: stores one or more bits.
- **Page**: the smallest read/write unit (~4–16 KB). Reads/writes are page-granular.
- **Block**: the smallest erase unit (~128–512 pages, ~512 KB–8 MB). Erase is block-granular.
- **Plane**: a group of blocks that can be programmed/erased in parallel.
- **Die**: a physical chip containing multiple planes.
- **Package**: the physical SSD containing multiple dies.

The asymmetry between page-granular writes and block-granular erases is the fundamental challenge of flash: you can't overwrite a page without erasing the whole block first. This is handled by the Flash Translation Layer (FTL).

### 2.3 Read, program, erase

**Read**: apply a read voltage to the control gate, measure the cell's threshold voltage (or current) to determine the stored value. Reads are fast (~50–100 µs for a page).

**Program**: apply a high voltage to inject electrons into the floating gate. Programming is slower than reading (~200–800 µs per page) and can only be done once per erase cycle (for SLC) or with multiple steps (for MLC/TLC/QLC).

**Erase**: apply a high voltage to remove electrons from the floating gate. Erase is the slowest operation (~1–10 ms per block) and is block-granular. Erase cycles degrade the oxide, limiting endurance.

### 2.4 Error correction

NAND flash is inherently unreliable: cells have wide threshold voltage distributions, reads can have bit errors, and writes can be imperfect. **ECC (Error Correction Code)** is essential. Modern SSDs use LDPC (Low-Density Parity-Check) codes, which are near-optimal for flash's error characteristics. LDPC can correct ~60–100 bit errors per codeword (depending on strength). Stronger ECC increases latency and reduces capacity but improves reliability.

## 3. SSD Controllers and the Flash Translation Layer

### 3.1 The FTL

The FTL is the firmware in the SSD controller that translates host logical block addresses (LBAs) to physical NAND locations. It handles:

- **Address mapping**: LBA → physical page mapping. Modern FTLs use dynamic mapping (per-block or per-page) for wear leveling and garbage collection.
- **Wear leveling**: distributing writes evenly across blocks to maximize endurance. Static wear leveling moves cold data to high-wear blocks; dynamic wear leveling swaps hot and cold blocks.
- **Garbage collection (GC)**: reclaiming space from blocks with invalid pages. GC reads valid pages, moves them to new blocks, and erases the old block. GC is the primary cause of write amplification.
- **Bad block management**: marking and avoiding bad blocks; remapping to spare blocks.
- **Read retry**: on read failure, trying different read voltages or refresh levels.
- **TRIM/discard**: informing the SSD that blocks are no longer needed, enabling proactive GC.

### 3.2 Write amplification

Write amplification (WA) is the ratio of data written to NAND vs. data written by the host. WA > 1 because:
- Pages must be erased before rewriting (block erase + page program).
- GC moves valid pages, causing additional writes.
- Over-provisioning (OP) space is used for GC and wear leveling.

WA is typically 1.5–5× for consumer SSDs, higher for QLC. Enterprise SSDs use larger OP (over-provisioning) and better GC algorithms to reduce WA.

### 3.3 Performance optimization

SSD controllers optimize performance through:
- **Parallelism**: multiple channels, dies, planes, and dies per package allow concurrent operations.
- **Read-ahead caching**: prefetching data likely to be read soon.
- **Write buffering**: absorbing small writes and combining them into larger sequential writes.
- **Garbage collection scheduling**: performing GC during idle time or when necessary.
- **TRIM/discard**: proactively erasing blocks the host has freed.

### 3.4 Interfaces

**NVMe (Non-Volatile Memory Express)**: the modern interface for SSDs, using PCIe. NVMe supports up to 64K queues, each with 64K commands, enabling massive parallelism. NVMe SSDs achieve ~3–7 GB/s sequential read, ~500K–1M IOPS random read.

**SATA**: the older interface, limited to ~600 MB/s sequential and ~100K IOPS. Still used in consumer systems but being replaced by NVMe.

**SAS**: enterprise interface, similar to SATA but with dual-port and higher reliability. Used in enterprise HDDs and SSDs.

## 4. Hard Disk Drives

### 4.1 Mechanics

HDDs store data on magnetic platters spinning at 5400–15000 RPM. A read/write head on an actuator arm moves across the platter to access data. Data is organized in tracks (concentric circles) and sectors (angular divisions). The platter is coated with magnetic material; the head reads/writes by magnetizing domains.

**Access time** = seek time (arm movement, ~3–15 ms) + rotational latency (waiting for sector to rotate under head, ~2–10 ms) + transfer time (data rate, ~100–250 MB/s). Total random access time is ~5–15 ms — 100–1000× slower than SSD.

### 4.2 Organization

HDDs use tracks, sectors, and cylinders. Modern HDDs use **zone bit recording** (ZBR) — outer tracks have more sectors than inner tracks to maximize capacity. **SMR (Shingled Magnetic Recording)** overlaps tracks to increase density but complicates writes (requires rewriting overlapping tracks).

### 4.3 Controllers

HDD controllers manage:
- **Servo system**: keeps the head positioned over the track (closed-loop feedback).
- **Read/write channel**: amplifies the tiny signals from the head, converts analog to digital, and performs ECC.
- **Actuator control**: moves the head to the target track.
- **Firmware**: manages bad sectors, error recovery, and performance optimization.

### 4.4 Performance characteristics

HDDs offer high capacity (up to 20+ TB per drive) and low cost (~$15–20/TB) but low IOPS (~100–200 random IOPS) and high latency (~5–15 ms). They're suitable for capacity-oriented workloads (archives, backups, media storage) but not for latency-sensitive applications.

## 5. Comparison and Use Cases

| Property | SSD (NAND) | HDD (Magnetic) |
|---|---|---|
| Latency | ~50–100 µs | ~5–15 ms |
| IOPS | ~500K–1M | ~100–200 |
| Sequential BW | ~3–7 GB/s | ~200–250 MB/s |
| Capacity | Up to ~30 TB | Up to ~30 TB |
| Cost/GB | ~$50–100/TB | ~$15–20/TB |
| Endurance | ~1K–100K P/E cycles | Effectively unlimited |
| Use cases | OS, databases, VMs | Archives, backups, media |

## 6. Emerging Technologies

### 6.1 HAMR and MAMR

**HAMR (Heat-Assisted Magnetic Recording)**: uses a laser to heat the media during write, enabling higher areal density. Seagate and WD are developing HAMR drives for 30+ TB capacity.

**MAMR (Microwave-Assisted Magnetic Recording)**: uses microwave energy to assist writing. Western Digital is developing MAMR.

### 6.2 SSD improvements

- **QLC/PLC**: higher density, lower endurance.
- **CXL-attached SSDs**: memory-mapped SSDs via CXL for lower latency.
- **Computational storage**: SSDs with processing capabilities (e.g., Samsung SmartSSD, ScaleFlux).

## 7. NVMe Internals: Queues, SQ/CQ, and Doorbells

NVMe replaces the legacy AHCI model (one command queue, one outstanding command at a time per port in practice) with a scalable submission/completion queue architecture designed for parallelism:

- **Submission Queues (SQ) and Completion Queues (CQ)** live in host DRAM, shared between driver and device. Each SQ/CQ pair is bound to a specific CPU core's affinity, eliminating the interrupt storms and lock contention that plagued AHCI. A modern NVMe SSD can expose up to 64K queues (though practical systems use a handful per CPU).
- **Doorbell registers** signal the device that new commands are in the SQ. The driver writes the SQ tail pointer to the doorbell; the device DMAs the commands, processes them, writes completions to the CQ, and rings the CQ doorbell to interrupt the host.
- **Commands are 64 bytes**, with a PRP/SGL list describing the data buffers — the device DMAs directly to/from host memory, no bounce buffers. This is why `O_DIRECT` I/O on NVMe is so efficient: the SSD reads user pages directly.

The performance consequence: a single NVMe drive can sustain hundreds of thousands of IOPS because multiple queues process commands in parallel across NAND channels and dies, and the host can pipeline thousands of outstanding commands. Queue depth (`nr_requests`, typically 128–1024 per queue) determines how much parallelism the device sees; too shallow and the NAND pipelines starve, too deep and latency suffers from queuing delay.

### 7.1 FTL Garbage Collection: The Hidden Cost

NAND flash can only program a page once between erases, and erase happens at block granularity (e.g., 256 pages per block). When the FTL needs to rewrite a page (because the logical block changed), it must: read the valid pages in the target block into DRAM, erase the whole block, then program all pages back — valid old data plus the new data. This is garbage collection, and it causes *write amplification*: the device writes more physical bytes than the host requested.

Write amplification is minimized by over-provisioning (keeping spare blocks so GC has slack) and by intelligent mapping: log-structured FTLs group writes by erase block, and wear leveling spreads erases evenly. Consumer SSDs typically have 7–28% over-provisioning; enterprise drives more. The `write amplification` factor is observable via SMART/NVMe attributes (`Available Spare`, `Percent Used`, `Data Units Written`) and explains why a "500 GB" SSD may only expose 460 GB — the hidden space is the GC slack.

## 8. HDD Deep Dive: The Mechanics of a Seek

A hard disk's latency is dominated by two mechanical delays that no amount of electronics can hide:

- **Seek time** (~3–10 ms average): the actuator arm must move the read/write head stack to the target track. Modern drives use voice-coil motors with closed-loop feedback; the head flies ~3 nm above the platter on an air bearing. Seek time depends on distance — a full-stroke seek across the platter is much slower than a short hop to an adjacent track. This is why sequential I/O (long tracks, minimal head movement) achieves 100–250 MB/s while random 4 KB I/O achieves only ~100–200 IOPS.
- **Rotational latency** (~2–8 ms average, half the rotation period): after the head arrives, it must wait for the target sector to rotate under it. A 7200 RPM drive rotates once per 8.33 ms; average wait is ~4.17 ms. This is why HDD random I/O latency is ~10 ms even for cached metadata.

The controller hides some of this with read-ahead (prefetching sectors after a read) and write caching (buffering writes in DRAM to batch them into sequential writes). SMR (shingled magnetic recording) drives trade rewrite complexity for density by overlapping tracks, requiring the drive to rewrite whole bands on update — fine for WORM/archive workloads, terrible for random rewrite.

## 9. Interface Comparison and Selection

| Property | SATA SSD | NVMe SSD | HDD | PMEM |
|---|---|---|---|---|
| Latency | ~50–100 µs | ~10–80 µs | ~5–10 ms | ~100–500 ns |
| Sequential BW | ~550 MB/s | ~3–7 GB/s | ~150–250 MB/s | ~2–4 GB/s |
| Random IOPS | ~50–90k | ~500k–1M+ | ~100–250 | N/A (memory-mapped) |
| Endurance | TBW-limited | TBW-limited | Effectively infinite | DWPD-limited |
| Cost/GB | ~$0.05–0.10 | ~$0.04–0.08 | ~$0.01–0.02 | ~$1–3 |

The selection rule: latency-critical working sets → NVMe; capacity/archive → HDD; write-heavy transactional → PMEM or high-TBW NVMe; boot/OS → NVMe. Most systems mix: NVMe for OS/apps, HDD or QLC SSD for bulk storage, PMEM for databases' hot structures.

## 10. Exercises

1. **NVMe queue math.** Given an NVMe SSD with 8 queues × 256 entries, compute the maximum outstanding commands and the theoretical IOPS ceiling at 10 µs per command per queue. Compare with a SATA SSD's single-queue limit.

2. **Write-amplification estimate.** A 1 TB SSD with 7% over-provisioning runs a workload writing 100 GB/day of random 4 KB blocks. Estimate the daily physical writes including GC overhead, and the drive's rated TBW lifetime. Explain why sequential writes have near-zero WA.

3. **HDD seek model.** Model seek time as `t = a + b·distance` with a=1 ms, b=0.05 ms/mm, and rotational latency = 4.17 ms. Compute total latency for (a) random 4 KB read, (b) sequential 1 MB read. Explain why HDDs need large sequential I/O sizes.

4. **SMART attribute tracking.** Use `smartctl -a` on an NVMe drive and identify `Percentage Used`, `Data Units Read/Written`, `Media Errors`, and `Available Spare`. Write a script that alerts when `Percentage Used` exceeds 80%.

5. **Queue-depth sweep.** Use `fio` to sweep `iodepth` from 1 to 256 on an NVMe SSD and plot IOPS vs. latency. Identify the knee where latency starts dominating and explain it in terms of queuing theory.

6. **SMR identification.** Research which consumer drives use SMR (shingled recording). Write a test that performs random 4 KB overwrites on an SMR drive vs. a CMR drive and measure the throughput collapse on SMR after the drive's CMR cache fills.

7. **NVMe interrupt affinity.** Inspect `/proc/interrupts` for an NVMe device and identify which CPUs handle its completion interrupts. Explain why spreading queues across cores reduces lock contention and improves tail latency, and how `irqbalance` or manual `smp_affinity` tuning helps.

## 11. Conclusion

Secondary storage is dominated by NAND flash (SSDs) and magnetic HDDs, each with distinct strengths. SSDs offer speed and low latency but limited endurance; HDDs offer capacity and low cost but high latency. Storage controllers — SSD controllers with FTL, HDD controllers with servo and read/write channels — are critical to performance and reliability. Understanding these technologies is essential for storage system design, performance tuning, and reliability engineering.

## 12. NAND Program/Erase Physics: Why Flash Is Hard

The three operations have radically different costs because they manipulate the same physical structure differently:

- **Erase** must remove *all* electrons from the floating gate (or charge-trap layer), which requires a high-voltage field across the tunnel oxide — typically 15–20 V applied to the substrate while the control gate is grounded. This high field stresses the oxide, and each erase cycle creates a small amount of permanent damage (trap generation in the oxide). This is the physical origin of the P/E cycle limit: after ~10^3–10^5 cycles (depending on SLC/MLC/TLC/QLC), the oxide can no longer reliably trap or release charge, and the cell's threshold voltage window collapses.
- **Program** injects electrons via Fowler-Nordheim tunneling or hot-carrier injection. For MLC/TLC/QLC, programming is done in multiple *passes*: the controller first programs all cells to a coarse intermediate state, then refines each cell to its final level with increasingly precise pulses. This is why TLC/QLC program latency (~500 µs–1 ms per page) is much worse than SLC (~200 µs) — more passes, more verify steps, tighter voltage margins.
- **Read** senses the cell's threshold voltage by applying a read voltage to the control gate and measuring whether the transistor conducts. Because the voltage distributions of adjacent states overlap (especially at 8 or 16 levels for TLC/QLC), reads use *soft-decision* decoding: the controller reads at multiple voltage thresholds, builds a likelihood histogram, and feeds it to the LDPC decoder rather than making a hard binary decision per bit.

**Read disturb** is a sneakier failure: reading one page can disturb neighboring pages in the same block because the read voltage partially activates unselected cells, causing slight charge leakage. Controllers mitigate this by tracking read counts per block and periodically refreshing (read+rewrite) heavily-read blocks — analogous to DRAM refresh but at much longer intervals.

**Data retention** degrades with temperature and P/E cycling: a TLC cell programmed at high temperature may lose its charge faster, causing read errors months later. Enterprise drives rate retention at 1 year at 30 °C after end-of-life cycling; consumer drives may specify only 3 months at 30 °C — a real concern for archived consumer SSDs stored in hot environments.

## 13. FTL Mapping Policies Compared

The Flash Translation Layer's address mapping determines wear leveling effectiveness and garbage collection efficiency:

| Policy | Granularity | Wear leveling | GC efficiency | Use case |
|---|---|---|---|---|
| **Block mapping** | LBA range → physical block | Poor (hot spots) | Poor (must move whole blocks) | Early SSDs |
| **Page mapping** | LBA page → physical page | Good | Good (any page movable) | High-end enterprise |
| **Hybrid/dynamic** | Mix of both | Good | Good | Most modern SSDs |
| **Log-structured** | Append-only log | Excellent | Excellent | Research/file-system-in-SSD |

Modern SSDs use *dynamic* mapping: the FTL keeps an in-DRAM mapping table (or a compressed/on-die version for large drives) and chooses physical pages to balance wear and minimize GC. The mapping table itself is a challenge — for a 4 TB drive with 4 KB pages, that's 1 billion entries; storing it in DRAM costs ~4 GB, so controllers use compression, on-die tables, or indirection.

**Garbage collection algorithms** matter as much as mapping: greedy GC picks the block with the most invalid pages (cheapest to reclaim); cost-benefit GC weighs reclaim benefit against the cost of moving valid pages (valid-page count × write cost); and wear-aware GC incorporates erase-count balancing. The choice affects write amplification directly — a poorly tuned GC can double WA on mixed workloads.

## 14. HDD Servo Systems and Recording Physics

An HDD's precision is extraordinary: the head flies ~3 nm above a platter rotating at ~120 m/s surface speed, held stable by a closed-loop servo that adjusts the actuator thousands of times per second. Two servo loops matter:

- **Track-following servo**: keeps the head centered on the track during reads/writes. Uses embedded servo bursts (dedicated sectors written on every track) or dedicated servo surfaces. Modern drives use **TMR (two-dimensional magnetic recording)** heads that can sense position in two axes.
- **Voice-coil actuator (VCA)**: moves the head stack across the platter. The VCA is a linear motor — current through a coil in a magnetic field produces force proportional to current. Seek time is dominated by the mechanical settling of this arm, not the electronics.

**Recording technologies** determine areal density:

- **PMR (perpendicular magnetic recording)**: bits stored vertically, allowing higher density than longitudinal. Standard since ~2006.
- **SMR (shingled magnetic recording)**: tracks overlap like roof shingles, increasing density ~20% but making random writes destructive — updating one track requires rewriting all overlapping tracks. SMR drives have a small CMR (conventional) cache zone for random writes; once it fills, throughput collapses to sequential-rewrite speed. This is why SMR drives are unsuitable for random-write workloads.
- **HAMR (heat-assisted magnetic recording)**: a laser heats a tiny spot to ~750 K during write, allowing smaller grains and higher density. Seagate shipped HAMR drives in 2023; densities exceed 3 Tb/in².
- **MAMR (microwave-assisted magnetic recording)**: uses a microwave-frequency field to assist switching, developed by Western Digital. Lower peak temperature than HAMR but more complex electronics.

## 15. Comparison Table: Storage Technology Selection

| Workload | Best technology | Why |
|---|---|---|
| OS boot, applications | NVMe SSD | Low latency, high IOPS |
| Databases (OLTP) | NVMe SSD or PMEM | Low latency, high IOPS; PMEM for hot structures |
| Bulk storage, archives | HDD | Lowest cost/GB, high capacity |
| Write-heavy logging | PMEM or high-TBW NVMe | Byte-addressable or high endurance |
| Media, backups | HDD or QLC SSD | Cost-effective capacity |
| Boot-critical | NVMe SSD | Fast startup, low latency |
| High-capacity nearline | HDD (HAMR) or QLC SSD | Density and cost |
