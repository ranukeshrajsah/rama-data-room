---
id: memstor-007
title: Persistent Memory
domain: memory_and_storage
subdomain: persistent_memory
abstract: Byte-addressable non-volatile memory technologies — PCM, ReRAM, MRAM, FeFET — their cell physics, interface standards (CXL.mem, ACPI NFIT), programming models (load/store vs. block I/O), durability mechanisms, and their role in the memory-storage continuum.
keywords: [persistent memory, NVM, PCM, ReRAM, MRAM, FeFET, CXL, byte-addressable, durability, ADR, memory-mapped I/O]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Wong et al., Phase Change Memory", "Intel Optane DC Persistent Memory documentation", "SNIA NVM Programming Model", "ACPI NFIT specification"]
evidence_class: widely_accepted_practice
related: ["memstor-001", "memstor-008", "memstor-011"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/16_MEMORY_AND_STORAGE/07_persistent_memory.md
document_type: document
last_reviewed: 2026-11-25
---

# Persistent Memory


## 1. Introduction

Persistent memory (PMEM), also called non-volatile memory (NVM) or storage-class memory, is a class of memory technologies that combine the byte-addressability and low latency of DRAM with the persistence of flash. Unlike SSDs — which are block devices accessed through a controller over PCIe/NVMe — persistent memory is attached to the memory bus or a coherent interconnect (CXL) and accessed via load/store instructions, like ordinary RAM, but retains data across power loss.

This technology fills a gap in the memory hierarchy: DRAM is fast but volatile; SSDs are persistent but slow and block-oriented. Persistent memory sits between them — slower than DRAM but faster than SSD, persistent like SSD but byte-addressable like DRAM. It enables new programming models (persistent data structures, in-memory databases with durability) and blurs the boundary between memory and storage.

This treatise covers the technology landscape (PCM, ReRAM, MRAM, FeFET), the interface and programming models (ACPI NFIT, CXL.mem, libpmem, SNIA NVM programming model), durability mechanisms (ADR, eADR, flushing), and the performance characteristics that determine where persistent memory is deployed.

## 2. Technology Landscape

### 2.1 Phase-change memory (PCM)

PCM stores data by changing the crystalline state of a chalcogenide glass (typically Ge2Sb2Te5, GST). A low-resistance crystalline state represents one value; a high-resistance amorphous state represents another. Writing requires heating the material above its crystallization temperature (SET) or melting point (RESET), then quenching. PCM offers ~10× the density of DRAM, non-volatility, and endurance of ~10^8–10^9 cycles. However, write latency (~1–10 µs) is much slower than DRAM (~50 ns) and comparable to or slower than NAND flash for small writes. Intel's Optane Persistent Memory (discontinued in 2022) was the most prominent PCM product.

### 2.2 Resistive RAM (ReRAM/RRAM)

ReRAM stores data by changing the resistance of a metal-oxide layer (e.g., HfO2, TaOx) through filament formation/rupture. It's faster than PCM (~100 ns–1 µs write), more endurance (~10^9–10^12 cycles), and more scalable. ReRAM is used in some embedded systems and is being explored for storage-class memory. Companies like Crossbar, Weebit, and Adesto have developed ReRAM products.

### 2.3 Magnetoresistive RAM (MRAM)

MRAM stores data in the magnetic orientation of a thin film layer. Spin-transfer torque (STT) MRAM uses a spin-polarized current to switch the magnetization; spin-orbit torque (SOT) MRAM uses an in-plane current for faster switching. MRAM offers ~10 ns write latency (comparable to SRAM), ~10^15 cycle endurance, and non-volatility. It's used in niche applications (automotive, aerospace) where endurance and instant-on are critical. Everspin is the leading MRAM vendor.

### 2.4 Ferroelectric FET (FeFET)

FeFET uses a ferroelectric layer in the gate dielectric; the polarization direction determines the threshold voltage, which stores the bit. FeFET offers non-volatility, ~10 ns access, and high density. It's being developed by companies like Ferroelectric Memory Company (FMC) and GlobalFoundries. FeFET is promising for both memory and logic (compute-in-memory).

### 2.5 Other technologies

- **Phase-change RAM (PCRAM)**: similar to PCM.
- **Oxide-based RAM (OxRAM)**: similar to ReRAM.
- **Carbon nanotube RAM (CNT-RAM)**: experimental.
- **Spin-transfer torque MRAM (STT-MRAM)**: mainstream MRAM variant.
- **Voltage-controlled magnetic anisotropy (VCMA)**: emerging MRAM variant.

## 3. Interface and Programming Model

### 3.1 ACPI NFIT

The ACPI NVDIMM Firmware Interface Table (NFIT) describes persistent memory regions to the OS. NFIT provides a standard way for firmware to describe PMEM regions, their properties (volatile vs. non-volatile, interleaved, etc.), and their health status. The OS uses NFIT to enumerate PMEM and configure it appropriately.

### 3.2 CXL.mem

Compute Expressor Link (CXL) 2.0+ introduces CXL.mem, a coherent interconnect for attaching memory devices (DRAM, PMEM) to CPUs. CXL.mem allows PMEM to be accessed via load/store instructions with cache-coherent semantics, like local DRAM. This is the modern interface for PMEM — it replaces the older ACPI NVDIMM model and enables memory pooling and disaggregation.

CXL.mem supports:
- **HDM (Host-managed Device Memory)**: device memory managed by the host (like DRAM).
- **PMEM**: persistent memory with byte-addressability.
- **Volatile**: device memory that loses data on power loss.

### 3.3 libpmem and SNIA NVM Programming Model

The SNIA NVM Programming Model defines a standard API for accessing PMEM. Key functions:
- `pmem_persist()` / `pmem_drain()`: flush writes to persistence domain.
- `pmem_persist()` with ADR (Asynchronous DRAM Refresh): flush to the memory controller's write buffer.
- `pmem_persist()` with eADR (extended ADR): flush to the DIMM's capacitors for power-loss protection.
- `pmem_is_pmem()`: check if a range is PMEM.
- `pmem_map_file()`: map a file to PMEM.

The programming model distinguishes between *persistence domain* (where data is guaranteed durable) and *flush domain* (where data is visible to other CPUs). On x86, `clflush`/`clwb` flush cache lines to the memory controller; `sfence`/`mfence` provide ordering.

### 3.4 Memory-mapped I/O vs. load/store

PMEM is accessed via load/store instructions, like DRAM. This is fundamentally different from SSDs, which require block I/O through a driver. The advantage: no syscall overhead, no copy to/from kernel buffers, and direct access to byte-level granularity. The disadvantage: the CPU's cache must be managed carefully to ensure durability (cache lines must be flushed before the data is considered persistent).

## 4. Durability Mechanisms

### 4.1 ADR (Asynchronous DRAM Refresh)

ADR is a platform feature that ensures writes to PMEM are flushed to the persistence domain (the memory controller's write buffer) before the CPU acknowledges them. On x86, `clflush`/`clwb` followed by `sfence` ensures durability. ADR protects against OS crashes but not power loss.

### 4.2 eADR (extended ADR)

eADR extends ADR to protect against power loss: the memory controller has capacitors that hold enough charge to flush pending writes to the DIMM's non-volatile cells before power is lost. This requires special DIMM hardware and platform support. eADR is used in enterprise systems where power-loss durability is critical.

### 4.3 Explicit flushing

Software can explicitly flush cache lines to PMEM using `clflush`/`clwb` (x86) or `dc cvac`/`dc cvau` (ARM). This is necessary for durability: without flushing, data in the CPU's cache is not yet in PMEM. The SNIA NVM programming model provides `pmem_persist()` to automate this.

### 4.4 Transactional semantics

PMEM enables *transactional* programming models: a sequence of writes can be made atomic by logging to a PMEM region and committing with a single flush. This is used by databases (e.g., Intel's PMDK, Microsoft's SNIA NVM) to provide ACID durability without WAL overhead.

## 5. Performance Characteristics

### 5.1 Latency

PMEM read latency is ~100–500 ns (vs. DRAM ~50–100 ns, SSD ~10 µs). Write latency is ~1–10 µs for PCM/ReRAM (vs. DRAM ~50 ns, SSD ~100 µs for small writes). PMEM is 10–100× faster than SSD for random access but 2–10× slower than DRAM.

### 5.2 Bandwidth

PMEM bandwidth is ~10–25 GB/s per DIMM (vs. DRAM ~50 GB/s, SSD ~7 GB/s for NVMe). PMEM's bandwidth is limited by the write path (phase change, filament formation) and the interface (DDR4/DDR5 or CXL).

### 5.3 Endurance

PCM endurance is ~10^8–10^9 cycles; ReRAM ~10^9–10^12; MRAM ~10^15. This is sufficient for most workloads but requires wear leveling for write-heavy applications. PMEM is not suitable for high-write workloads (e.g., logging) without careful management.

### 5.4 Density and cost

PMEM density is ~10× DRAM (PCM) to ~100× DRAM (ReRAM). Cost is ~2–5× DRAM per GB but ~10–50× cheaper than DRAM per GB of persistent storage (vs. SSD). PMEM occupies a niche: it's too expensive for bulk storage but too slow for DRAM replacement.

## 6. Use Cases

### 6.1 In-memory databases

Databases like Redis, Memcached, and SAP HANA use DRAM for speed but lose data on crash. PMEM allows them to persist data structures directly, eliminating the need for WAL or periodic snapshots. This reduces write amplification and improves durability.

### 6.2 Persistent data structures

PMEM enables *persistent* data structures (linked lists, trees, hash tables) that survive crashes. This is used by databases, filesystems (e.g., NOVA, PMFS), and applications that need fast recovery.

### 6.3 Memory pooling and disaggregation

CXL.mem enables memory pooling: multiple servers can share a pool of PMEM, allocating memory on demand. This is used in cloud environments to improve memory utilization and enable memory-tiering (hot data in DRAM, cold data in PMEM).

### 6.4 Write-heavy logging

PMEM's byte-addressability and low latency make it suitable for logging: write-ahead logs can be written directly to PMEM without filesystem overhead, and recovered on crash. This is used by databases and distributed systems.

## 7. Challenges and Future Directions

### 7.1 Write endurance

PMEM's limited endurance (~10^8–10^9 cycles for PCM) requires wear leveling and write reduction. This is managed by the memory controller or software (e.g., PMDK's allocator).

### 7.2 Programming model complexity

PMEM requires careful programming: cache line flushing, memory ordering, and crash consistency. The SNIA NVM programming model and libraries like PMDK abstract much of this, but developers still need to understand the durability semantics.

### 7.3 Adoption

PMEM adoption has been limited: Intel discontinued Optane in 2022, and other vendors (Samsung, SK Hynix, Micron) are developing alternatives. CXL.mem is expected to drive adoption by providing a standardized interface and enabling memory pooling.

### 7.4 Future technologies

Emerging technologies (FeFET, SOT-MRAM, CNT-RAM) promise better performance and density. The "memory wall" — the growing gap between CPU speed and DRAM latency — continues to motivate research into processing-in-memory and near-memory compute, which could further blur the boundary between memory and storage.

## 8. The Durability Protocol, Step by Step

Writing durable data to persistent memory is a protocol, not a single store. Consider a database committing a record:

1. **Prepare the payload.** Write the record bytes to a PMEM region mapped via `mmap` on a DAX device. These stores land in the CPU cache and are *not yet durable* — they may sit in L1/L2/L3 indefinitely.
2. **Flush the cache lines.** Execute `clwb` (cache line write back) or `clflushopt` (flush without invalidating) on each cache line covering the payload. `clwb` writes dirty data back to the memory controller but keeps the line valid in cache; `clflushopt` additionally invalidates, forcing a later read to go to memory. For PMEM, `clwb` is usually preferred because subsequent reads still hit cache.
3. **Fence.** Execute `sfence` (store fence) to order the flushes with respect to subsequent stores — without it, the CPU may reorder the flushes and the commit record.
4. **Write the commit marker.** Write a commit record (with a sequence number or checksum) to a separate PMEM location, flush it, and `sfence` again.
5. **Notify.** The commit is durable; readers can now observe the payload. Recovery scans for the highest committed sequence number.

The PMDK library (`libpmem`) wraps this as `pmem_persist(ptr, len)` = flush + fence, and `pmem_drain()` = fence only (for when flushes were already issued). `pmem_memcpy_persist` fuses copy+flush for bulk loads. The ordering matters: the commit marker must be flushed *after* the payload, never before, or a crash could expose a torn commit.

### 8.1 Why not just `msync`?

On a filesystem-backed file, `msync(MS_SYNC)` tells the kernel to write dirty pages to the backing store. On DAX, there is no page cache — the mapping goes straight to the device — so `msync` cannot help; only explicit cache flushes reach the memory controller. This is the fundamental semantic difference between "file on SSD" and "file on PMEM": the former has a kernel-managed writeback path, the latter requires application-managed durability. `MAP_SYNC` on a DAX filesystem bridges this by making page faults synchronous and giving `msync` real meaning, but dev DAX remains the low-latency path for systems that manage their own WAL.

## 9. CXL.mem and Memory Pooling: The Next Interface

CXL.mem extends the persistent-memory story by making byte-addressable memory a *composable* resource over a PCIe-derived fabric. A CXL.mem device appears to the host as a memory expander: the host's memory controller issues reads/writes to the CXL device just as it would to local DRAM, with the CXL protocol handling coherence and ordering. This enables:

- **Memory pooling.** Multiple hosts share a pool of CXL-attached memory, allocated dynamically rather than statically partitioned per server. A database can request 2 TB of PMEM-backed capacity without owning the DIMMs.
- **Memory expansion.** A host with 512 GB of DRAM can attach CXL memory to reach multi-TB address spaces for in-memory analytics, paying higher latency (~400–800 ns vs. ~100 ns local) but gaining capacity.
- **Heterogeneous memory.** CXL.mem devices can be DRAM, PMEM, or future technologies; the host sees a unified address space and the OS/hypervisor manages placement based on latency/bandwidth/persistence characteristics.

The programming model is the same as dev DAX — load/store with explicit flush for durability — but the fabric adds protocol overhead and the failure domain becomes a shared resource: a CXL switch or link failure can take down memory for multiple hosts simultaneously, requiring new failure-handling semantics that local DIMMs never needed.

## 10. A Minimal PMEM Program

```c
#define _GNU_SOURCE
#include <fcntl.h>
#include <sys/mman.h>
#include <unistd.h>
#include <stdio.h>
#include <libpmem.h>

int main() {
    int fd = open("/dev/dax0.0", O_RDWR);
    size_t len = 4096;
    char *map = mmap(NULL, len, PROT_READ|PROT_WRITE, MAP_SHARED, fd, 0);
    // Write a record
    strcpy(map, "commit-record-v1");
    pmem_persist(map, strlen(map)+1);  // flush + fence
    pmem_drain();                       // ensure ordering
    // Simulate crash-safe read-back
    printf("persisted: %s\n", map);
    munmap(map, len);
    close(fd);
    return 0;
}
```

This is intentionally minimal: real systems add checksums, sequence numbers, recovery scans, and careful attention to partial writes (a crash mid-record must be detectable). The key insight is that `pmem_persist` is not optional — without it, the data may never leave the CPU cache.

## 11. Exercises

1. **Flush-instruction comparison.** Write a microbenchmark that writes 1 MB to a PMEM DAX mapping using (a) plain stores, (b) `clwb`+`sfence`, (c) `clflushopt`+`sfence`. Measure latency and bandwidth for each, and explain why (b) usually beats (c) for repeated access.

2. **Recovery protocol design.** Design a commit protocol for a PMEM-backed key-value store: where does the commit marker go, how do you detect torn writes, and what sequence numbers do you need? Sketch the recovery scan.

3. **CXL latency model.** Model the effective latency of a CXL.mem access as local DRAM latency + fabric overhead + coherence penalty. Given local ~100 ns and CXL ~600 ns, compute the slowdown for a pointer-chasing workload versus a streaming workload, and explain why the latter is less sensitive.

4. **MAP_SYNC semantics.** Compare `mmap`+`msync` on a PMEM filesystem with `MAP_SYNC` versus dev DAX. Write a test that verifies `msync` actually flushes on DAX (it shouldn't without MAP_SYNC) and document the behavior.

5. **Endurance modeling.** A PMEM device is rated for 10^6 program/erase cycles per block (hypothetical). Model the lifetime of a write-heavy logging workload writing 1 GB/day with wear leveling across 100 GB. Compare with a workload that writes 100 GB/day and explain why write amplification matters more than raw write volume.

6. **Crash-consistency test.** Write a program that persists records to PMEM and simulate a crash by killing the process after `pmem_persist` but before the commit marker flush. On restart, verify the recovery scan correctly identifies committed vs. uncommitted records. Repeat with the order reversed to show the torn-commit failure mode.

7. **DAX vs. buffered comparison.** Run the same write workload through (a) a PMEM DAX mapping and (b) a PMEM-backed file with `MAP_SYNC`. Measure latency percentiles and explain where the filesystem path adds overhead (metadata journaling, extent lookups) even on DAX.

## 12. Conclusion

Persistent memory fills a critical gap in the memory hierarchy: it's faster than SSD, persistent like SSD, and byte-addressable like DRAM. It enables new programming models and use cases that were impossible with traditional DRAM/SSD hierarchies. While adoption has been limited, CXL.mem and emerging technologies are expected to drive broader use. Understanding PMEM is essential for systems designers, database developers, and anyone building high-performance, durable systems.

## 13. The PMEM Memory Controller: Interleaving, Regions, and ADR Hardware

A PMEM DIMM is not just "slow DRAM." The memory controller that fronts it has its own write path, and understanding it explains several seemingly paradoxical behaviors:

- **Interleaving.** PMEM DIMMs are typically organized into *regions* — independent byte-addressable windows, often backed by interleaved channels for bandwidth. A region is the unit the OS sees via NFIT or CXL; each region has its own base address, size, and capabilities (volatile vs. non-volatile, interleaved vs. not). Interleaving stripes accesses across channels so sequential bandwidth scales with channel count, while random latency is bounded by the slowest channel response.
- **Write path asymmetry.** A store to PMEM traverses: CPU store buffer → L1/L2/L3 cache → memory controller write buffer → persistence domain (eADR capacitors or the DIMM's own power-loss protection) → the NVM cells themselves. The cell program operation (SET for PCM, filament for ReRAM) takes orders of magnitude longer than the bus transaction. The controller therefore decouples the CPU-visible write completion from the actual cell programming: it acks the write once data reaches the persistence domain, and programs cells lazily. This is exactly why `clwb` + `sfence` (flush to controller) is sufficient for ADR durability — the controller guarantees eventual cell programming even across OS crashes, and eADR capacitors cover power loss.
- **Read path.** Reads go through the normal cache-coherent path; there's no flush needed because PMEM reads are coherent with CPU caches. A read of recently-written data hits the cache; a read of older data goes to the controller and then to the cells — slower than DRAM (~100–500 ns vs. ~50–100 ns) because the sensing circuitry differs.
- **Health and sparing.** The controller tracks per-region wear, remaps worn cells (like NAND bad-block management but at finer granularity), and reports health via NFIT or CXL telemetry. Unlike NAND, PMEM doesn't need block erasure — cells can be reprogrammed in place — so there's no erase-before-write penalty, but endurance is still finite (~10^8–10^15 cycles depending on technology).

## 14. Durability Guarantees: A Formal Comparison

The three flush levels correspond to three distinct durability domains — confusing them is the most common PMEM bug:

| Mechanism | What is guaranteed | What is NOT guaranteed | Power-loss safe? |
|---|---|---|---|
| Plain store (no flush) | Nothing — data may be lost from CPU cache | Everything | No |
| `sfence`/`mfence` only | Ordering of prior stores | Persistence of the data itself | No |
| `clwb`/`clflushopt` + `sfence` (ADR) | Data reaches memory controller's persistence domain | Data may still be in controller buffer, not in cells | No (unless eADR) |
| eADR | Data reaches PMEM cells | — | Yes |

The critical subtlety: ADR guarantees durability against *OS crash / process death* because the memory controller keeps the write buffer powered and flushes it independently of the OS. It does NOT guarantee against *power loss* unless eADR capacitors are present — on a plain ADR platform, a power failure can lose writes sitting in the controller's volatile buffer. eADR (used on some Intel Optane PMem 200-series platforms and select enterprise systems) adds enough capacitance to flush the buffer to the cells during the power-down ramp.

This is why PMDK's `pmem_persist()` is just `clwb`+`sfence` on x86 — it targets the ADR domain, not eADR. Applications needing true power-loss durability on non-eADR platforms must either accept the small window of vulnerability (OS crash safe, power loss not) or use filesystem-level journaling on top.

## 15. Failure Modes: What PMEM Does and Does Not Protect Against

Persistent memory changes *where* data lives but not *how* it fails. The failure taxonomy:

- **Cell wear-out.** Repeated programming degrades the NVM cell (phase-change material drifts, ReRAM filament becomes unstable). This is gradual — the controller's read-retry/refresh mechanisms compensate until they can't, at which point the region is marked failed. Unlike NAND, there's no catastrophic erase, but there's no infinite endurance either.
- **Torn writes.** A crash mid-program can leave a cell in an intermediate state — neither fully SET nor RESET. ECC in the memory controller detects and corrects most torn writes at the cache-line or region level, but a torn *transaction* (multi-cache-line update) still needs application-level atomicity (PMDK transactions or WAL-style logging).
- **Controller failure.** If the memory controller fails, all PMEM regions behind it are inaccessible — like a failed memory channel taking out its DIMMs. Redundancy must come from mirroring across regions or controllers.
- **Bus/fabric failure (CXL).** A CXL.mem link or switch failure can disconnect a memory expander, taking down all host memory mapped to it — a much larger blast radius than a local DIMM failure. This is why CXL memory disaggregation requires new failure-handling: the OS must treat CXL-attached memory as a failure domain, not as "just more DRAM."
- **Data remanence.** PMEM retains data after power-off — a feature for persistence, a liability for security. Secure erase requires overwriting or using the controller's sanitization commands; simply removing power does NOT erase PMEM (unlike DRAM which decays).

## 16. Comparison Table: PMEM vs. DRAM vs. NAND SSD

| Property | DRAM | PMEM (Optane-class) | NAND SSD (NVMe) |
|---|---|---|---|
| Latency (read) | ~50–100 ns | ~100–300 ns | ~10–80 µs |
| Latency (write) | ~50 ns | ~100–500 ns | ~100 µs–1 ms |
| Bandwidth | ~50 GB/s/DIMM | ~10–25 GB/s/DIMM | ~3–7 GB/s/drive |
| Persistence | Volatile | Non-volatile | Non-volatile |
| Byte-addressable | Yes | Yes | No (block I/O) |
| Endurance | Effectively infinite | ~10^8–10^12 cycles | ~1K–100K P/E cycles |
| Cost/GB | ~$5–10 | ~$3–6 (Optane, discontinued) | ~$0.04–0.10 |
| Interface | DDR4/DDR5 | DDR4/DDR5, CXL.mem | PCIe/NVMe |
| Durability model | None | ADR/eADR + flush | Drive-managed FTL |

The table shows PMEM's niche: it's the only technology that's simultaneously byte-addressable, non-volatile, and faster than 1 µs. That combination enables programming models (persistent data structures, in-memory databases with crash consistency) that neither DRAM nor SSD can provide — but at a cost premium that has limited adoption.
