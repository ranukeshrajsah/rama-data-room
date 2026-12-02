---
id: "15-04"
title: "Bus and Interconnect Architectures: PCIe, CXL, AXI, and On-Chip Networks"
domain: "Hardware Design"
subdomain: "Interconnects"
abstract: "A detailed treatment of bus and interconnect architectures: the evolution from shared buses to point-to-point links and networks-on-chip. Covers PCIe (Peripheral Component Interconnect Express), CXL (Compute Express Link), ARM AXI/CHI, Intel QuickPath/UPI, and on-chip network designs."
keywords: ["interconnect", "PCIe", "CXL", "AXI", "CHI", "bus", "NoC", "QuickPath", "UPI"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.7"
sources:
  - "PCIe Base Specification"
  - "CXL Specification"
  - "ARM AMBA specifications (AXI, CHI)"
  - "Hennessy & Patterson, Computer Architecture"
evidence_class: "officially_specified"
related: ["13-13", "15-03", "15-05"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/15_HARDWARE_DESIGN/04_bus_and_interconnect_architectures.md
document_type: document
last_reviewed: 2026-11-25
---

# Bus and Interconnect Architectures


## 1. Interconnect Evolution

Computer interconnects have evolved:

- **Shared buses** (1970s-80s): single bus, all devices share bandwidth.
- **Hierarchical buses** (1990s): local buses + system bus.
- **Point-to-point links** (2000s): dedicated links between devices.
- **Networks-on-chip** (2010s+): mesh/torus interconnects for manycore.

Modern systems use a mix: on-chip NoC + off-chip point-to-point links.

## 2. PCIe (Peripheral Component Interconnect Express)

**PCIe** is the dominant I/O interconnect:

- **Serial point-to-point**: dedicated link between two devices.
- **Lanes**: x1, x2, x4, x8, x16.
- **Generations**: Gen1 (2.5 GT/s) to Gen5 (32 GT/s), Gen6 (64 GT/s).
- **Switching**: PCIe switches connect multiple devices.
- **Protocols**: layered (physical, data link, transaction).

PCIe topology:

```
CPU/Root Complex
  ├── PCIe Switch
  │   ├── GPU
  │   ├── NVMe SSD
  │   └── Network card
  └── Direct device
```

PCIe advantages:

- **Scalable bandwidth**: more lanes = more bandwidth.
- **Hot-plug**: devices can be added/removed.
- **Low latency**: point-to-point, no bus contention.

PCIe limitations:

- **Point-to-point**: can't share directly.
- **Switching cost**: switches add latency/cost.
- **Power**: high-speed serial links consume power.

## 3. CXL (Compute Express Link)

**CXL** extends PCIe for coherent memory:

- **CXL.io**: PCIe-compatible I/O.
- **CXL.cache**: cache-coherent device memory.
- **CXL.mem**: memory expansion/pooling.

CXL enables:

- **Memory pooling**: share memory across CPUs.
- **Memory expansion**: add DRAM via CXL devices.
- **Accelerator coherence**: coherent access to host memory.

CXL is emerging (2022+) for datacenter disaggregated memory.

## 4. On-Chip Interconnects

### ARM AMBA

- **AXI (Advanced eXtensible Interface)**: high-performance, multiple
  outstanding transactions.
- **AHB (Advanced High-performance Bus)**: simpler, lower performance.
- **APB (Advanced Peripheral Bus)**: low-power, low-performance.
- **CHI (Coherent Hub Interface)**: coherent interconnect for multicore.

AXI is the de facto standard for ARM SoC interconnect.

### Intel Interconnects

- **QuickPath Interconnect (QPI)**: CPU-to-CPU, replaced by UPI.
- **Ultra Path Interconnect (UPI)**: CPU-to-CPU, current.
- **DMI (Direct Media Interface)**: CPU-to-chipset.

### Network-on-Chip (NoC)

Modern manycore processors use NoC:

- **Mesh/torus**: cores as nodes in 2D grid.
- **Packet-switched**: messages routed through network.
- **Scalable**: bandwidth scales with core count.

NoC used in: Intel Xeon (mesh), AMD EPYC (Infinity Fabric), GPUs.

## 5. Interconnect Topologies

- **Bus**: shared medium, simple, limited bandwidth.
- **Crossbar**: full connectivity, fast, area-intensive.
- **Ring**: circular, simple, limited bandwidth.
- **Mesh**: 2D grid, scalable, good for manycore.
- **Tree/hierarchy**: clusters with local interconnect.
- **Hybrid**: combination of topologies.

## 6. Coherence Across Interconnects

Interconnects must support coherence:

- **Snooping**: broadcast on shared bus/interconnect.
- **Directory**: centralized tracking.
- **CHI**: ARM's coherent interconnect protocol.
- **CXL.cache**: coherent device memory.

## 7. Performance Considerations

- **Bandwidth**: total data rate.
- **Latency**: time to deliver data.
- **Scalability**: bandwidth with device/core count.
- **Power**: interconnect is significant power consumer.
- **Protocol overhead**: efficiency of protocol.

## 8. Emerging Interconnects

- **UCIe (Universal Chiplet Interconnect Express)**: chiplet interconnect.
- **BoW (Bunch of Wires)**: high-bandwidth chiplet interconnect.
- **AIB (Advanced Interface Bus)**: chiplet standard.
- **NVLink**: NVIDIA's GPU interconnect (now NVLink-C2C).

## 10. Worked Example: PCIe Lane Bandwidth

PCIe generations and bandwidth (per lane, bidirectional):

| Gen | Speed | Encoding | Per-lane BW | x16 total |
|---|---|---|---|---|
| 3.0 | 8 GT/s | 128b/130b | ~985 MB/s | ~15.75 GB/s |
| 4.0 | 16 GT/s | 128b/130b | ~1.97 GB/s | ~31.5 GB/s |
| 5.0 | 32 GT/s | 128b/130b | ~3.94 GB/s | ~63 GB/s |
| 6.0 | 64 GT/s | PAM4 | ~7.88 GB/s | ~126 GB/s |
| 7.0 | 128 GT/s | PAM4+ | ~15.75 GB/s | ~252 GB/s |

**Note:** bandwidth is bidirectional — x16 Gen5 can do 63 GB/s each way
simultaneously, ~126 GB/s aggregate.

## 11. PCIe Topology: Root Complex, Switches, Endpoints

```
CPU (Root Complex)
  ├── PCIe Switch → GPU, NVMe SSD, NIC
  ├── PCIe Switch → another switch → more devices
  └── Direct attach → NVMe SSD
```

**Key concepts:**
- **Root complex:** in CPU, initiates transactions.
- **Endpoint:** device (GPU, SSD, NIC) — responds to requests.
- **Switch:** connects multiple endpoints, routes transactions.
- **Lane bifurcation:** x16 slot can split into x8+x8 or x4+x4+x4+x4
  for multiple devices.

## 12. CXL: Coherent Interconnect Over PCIe

CXL (Compute Express Link) extends PCIe with cache coherence:

- **CXL.io:** PCIe-compatible I/O — no coherence (baseline).
- **CXL.cache:** device can cache host memory — coherent caching.
- **CXL.mem:** host can access device memory — coherent memory pooling.

**Use cases:**
- Memory expansion: attach CXL DRAM to CPU — pool memory across servers.
- Accelerators: GPU/FPGA with coherent memory access.
- Storage: CXL-attached SSDs with lower latency.

**CXL 3.0:** adds multi-level switching, memory pooling, fabric
capabilities — true disaggregated memory.

## 13. UALink: The Open GPU Interconnect

UALink (Ultra Accelerator Link) — open spec backed by AMD, Intel,
Microsoft, Meta, Broadcom — aims to be the open equivalent of NVIDIA's
proprietary NVLink:

- **Goal:** standardized GPU-GPU and GPU-CPU coherent interconnect.
- **Status:** specification released 2024, products expected 2025+.
- **Significance:** could break NVIDIA's NVLink monopoly, enabling
  multi-vendor AI clusters.

## 14. Other Interconnects

| Interconnect | Use case | Bandwidth | Coherence |
|---|---|---|---|
| NVLink 4.0 | NVIDIA GPU-GPU | ~900 GB/s | Yes (NVLink-C2C for Grace) |
| Infinity Fabric | AMD CPU-GPU/CPU-CPU | ~256 GB/s | Yes |
| UPI (Ultra Path Interconnect) | Intel CPU-CPU | ~100 GB/s | Directory-based |
| QPI (legacy) | Intel CPU-CPU (pre-2017) | ~50 GB/s | Yes |
| RapidIO | Embedded/defense | ~50 GB/s | Optional |
| Ethernet/RoCE | Network/storage | ~400 Gb/s | No (RDMA) |
| InfiniBand | HPC/AI | ~400 Gb/s | No (RDMA) |

## 15. Exercises

1. A GPU needs 1 TB/s to HBM. How many PCIe 5.0 x16 links needed?
   Why do GPUs use NVLink instead?
2. CXL.mem allows a CPU to access remote memory at ~200ns latency vs.
   local ~80ns. For a workload with 10% remote accesses, what's the
   performance impact?
3. Compare NVLink (900GB/s, proprietary) vs. UALink (open, TBD). What
   are the ecosystem implications?
4. A server has 8 PCIe 5.0 x16 slots. Max aggregate bandwidth? If you
   populate 4 with GPUs, what's the bottleneck?

## 16. Interconnect Topology and Routing

**PCIe topology:**

```
Root Complex (CPU)
  ├── Switch 0 → Endpoint A, Endpoint B
  ├── Switch 1 → Switch 2 → Endpoint C, Endpoint D
  └── Endpoint E (direct attach)
```

**Routing:**
- Transactions route through switches based on destination ID.
- Switches have routing tables — configured at enumeration.
- Peer-to-peer transactions can bypass root complex (if supported).

**Latency:**
- Direct attach: ~500ns–1µs.
- Through 1 switch: ~1–2µs.
- Through 2 switches: ~2–3µs.

## 17. Bandwidth Aggregation and Bottlenecks

**Bottleneck analysis:**

```
CPU → PCIe switch → GPU
  32 GB/s          32 GB/s
```

If GPU needs 1 TB/s to HBM but PCIe only provides 32 GB/s → GPU is
starved. This is why GPUs use NVLink (900 GB/s) for GPU-GPU
communication, not PCIe.

**Aggregation:**
- Multiple PCIe links can be aggregated (e.g., 2× x16 = 4× bandwidth).
- NVLink provides 900 GB/s — 14× PCIe 5.0 x16.

## 18. Exercises (continued)

5. A system has 4 GPUs on PCIe 5.0 x16. Each GPU needs 900 GB/s for
   training. Is PCIe sufficient? What interconnect is needed?
6. Compare NVLink vs. UALink: which is more likely to succeed?
   Why?
7. CXL.mem allows memory pooling. Design a 4-server cluster with
   pooled memory — what's the architecture?
8. Interconnect latency: PCIe ~1µs, NVLink ~500ns, on-die ~1ns.
   How does this affect distributed computing?

## 19. Interconnect Topology and Routing

**PCIe topology:**

```
Root Complex (CPU)
  ├── Switch 0 → Endpoint A, Endpoint B
  ├── Switch 1 → Switch 2 → Endpoint C, Endpoint D
  └── Endpoint E (direct attach)
```

**Routing:**
- Transactions route through switches based on destination ID.
- Switches have routing tables — configured at enumeration.
- Peer-to-peer transactions can bypass root complex (if supported).

**Latency:**
- Direct attach: ~500ns–1µs.
- Through 1 switch: ~1–2µs.
- Through 2 switches: ~2–3µs.

## 20. Bandwidth Aggregation and Bottlenecks

**Bottleneck analysis:**

```
CPU → PCIe switch → GPU
  32 GB/s          32 GB/s
```

If GPU needs 1 TB/s to HBM but PCIe only provides 32 GB/s → GPU is
starved. This is why GPUs use NVLink (900 GB/s) for GPU-GPU
communication, not PCIe.

**Aggregation:**
- Multiple PCIe links can be aggregated (e.g., 2× x16 = 4× bandwidth).
- NVLink provides 900 GB/s — 14× PCIe 5.0 x16.

## 21. Exercises (continued)

17. A system has 4 GPUs on PCIe 5.0 x16. Each GPU needs 900 GB/s for
    training. Is PCIe sufficient? What interconnect is needed?
18. Compare NVLink vs. UALink: which is more likely to succeed?
    Why?
19. CXL.mem allows memory pooling. Design a 4-server cluster with
    pooled memory — what's the architecture?
20. Interconnect latency: PCIe ~1µs, NVLink ~500ns, on-die ~1ns.
    How does this affect distributed computing?

## 21. PCIe Generations and Bandwidth

PCIe generations and bandwidth (per lane, bidirectional):

| Gen | Speed | Encoding | Per-lane BW | x16 total |
|---|---|---|---|---|
| 3.0 | 8 GT/s | 128b/130b | ~985 MB/s | ~15.75 GB/s |
| 4.0 | 16 GT/s | 128b/130b | ~1.97 GB/s | ~31.5 GB/s |
| 5.0 | 32 GT/s | 128b/130b | ~3.94 GB/s | ~63 GB/s |
| 6.0 | 64 GT/s | PAM4 | ~7.88 GB/s | ~126 GB/s |
| 7.0 | 128 GT/s | PAM4+ | ~15.75 GB/s | ~252 GB/s |

**Note:** bandwidth is bidirectional — x16 Gen5 can do 63 GB/s each way
simultaneously, ~126 GB/s aggregate.

## 22. CXL: Coherent Interconnect Over PCIe

CXL (Compute Express Link) extends PCIe with cache coherence:

- **CXL.io:** PCIe-compatible I/O — no coherence (baseline).
- **CXL.cache:** device can cache host memory — coherent caching.
- **CXL.mem:** host can access device memory — coherent memory pooling.

**Use cases:**
- Memory expansion: attach CXL DRAM to CPU — pool memory across servers.
- Accelerators: GPU/FPGA with coherent memory access.
- Storage: CXL-attached SSDs with lower latency.

**CXL 3.0:** adds multi-level switching, memory pooling, fabric
capabilities — true disaggregated memory.

## 23. Exercises (continued)

21. A GPU needs 1 TB/s to HBM. How many PCIe 5.0 x16 links needed?
    Why do GPUs use NVLink instead?
22. CXL.mem allows a CPU to access remote memory at ~200ns latency vs.
    local ~80ns. For a workload with 10% remote accesses, what's the
    performance impact?
23. Compare NVLink (900GB/s, proprietary) vs. UALink (open, TBD). What
    are the ecosystem implications?
24. A server has 8 PCIe 5.0 x16 slots. Max aggregate bandwidth? If you
    populate 4 with GPUs, what's the bottleneck?

## 23. UALink: The Open GPU Interconnect

UALink (Ultra Accelerator Link) — open spec backed by AMD, Intel,
Microsoft, Meta, Broadcom — aims to be the open equivalent of NVIDIA's
proprietary NVLink:

- **Goal:** standardized GPU-GPU and GPU-CPU coherent interconnect.
- **Status:** specification released 2024, products expected 2025+.
- **Significance:** could break NVIDIA's NVLink monopoly, enabling
  multi-vendor AI clusters.

## 24. Other Interconnects

| Interconnect | Use case | Bandwidth | Coherence |
|---|---|---|---|
| NVLink 4.0 | NVIDIA GPU-GPU | ~900 GB/s | Yes (NVLink-C2C for Grace) |
| Infinity Fabric | AMD CPU-GPU/CPU-CPU | ~256 GB/s | Yes |
| UPI (Ultra Path Interconnect) | Intel CPU-CPU | ~100 GB/s | Directory-based |
| QPI (legacy) | Intel CPU-CPU (pre-2017) | ~50 GB/s | Yes |
| RapidIO | Embedded/defense | ~50 GB/s | Optional |
| Ethernet/RoCE | Network/storage | ~400 Gb/s | No (RDMA) |
| InfiniBand | HPC/AI | ~400 Gb/s | No (RDMA) |

## 25. Exercises (continued)

25. A system has 4 GPUs on PCIe 5.0 x16. Each GPU needs 900 GB/s for
    training. Is PCIe sufficient? What interconnect is needed?
26. Compare NVLink vs. UALink: which is more likely to succeed?
    Why?
27. CXL.mem allows memory pooling. Design a 4-server cluster with
    pooled memory — what's the architecture?
28. Interconnect latency: PCIe ~1µs, NVLink ~500ns, on-die ~1ns.
    How does this affect distributed computing?

## 9. Summary

- Interconnect evolution: shared bus → point-to-point → NoC.
- PCIe: serial point-to-point, scalable lanes, dominant I/O.
- CXL: coherent memory, pooling, expansion (emerging).
- ARM AMBA: AXI (high-perf), AHB (mid), APB (low), CHI (coherent).
- Intel: QPI/UPI (CPU-CPU), DMI (CPU-chipset).
- NoC: mesh/torus for manycore.
- Topologies: bus, crossbar, ring, mesh, tree, hybrid.
- Coherence: snooping, directory, CHI, CXL.
- Emerging: UCIe, BoW, AIB, NVLink.
- Performance: bandwidth, latency, scalability, power, overhead.

## 26. PCIe Transaction Layer: Message Types and Ordering

PCIe is not a raw pipe — it is a packet-switched transaction protocol
with three layers (physical, data-link, transaction). The transaction
layer defines the message types that determine both capability and
correctness:

- **MRd / MWr** (Memory Read/Write): the workhorse — reads and writes to
  a 32/64-bit address space (actually a 64-bit address with attributes).
- **IORd / IOWr** (I/O Read/Write): legacy port-I/O emulation, rarely
  used today.
- **CfgRd0/CfgWr0, CfgRd1/CfgWr1** (Configuration): enumerate and
  configure devices during boot.
- **Cpl / CplD** (Completion with/without data): responses to non-posted
  requests (reads). Posted writes (MWr) get no completion.
- **Msg** (Message): interrupts (MSI/MSI-X), errors, flow control.
- **PRd/PRs/AtomicOps** (Prefetch/Atomic): optional fetch hints and
  atomic operations used by coherent fabrics like CXL.

**Ordering rules.** PCIe guarantees ordering *per traffic class and per
address relationship*: posted writes may pass reads to different
addresses (that's the point of posted semantics — no completion means no
stall), but reads to the same address region cannot be reordered, and
non-posted requests never pass each other. This relaxed ordering is what
lets a GPU saturate a link with writes while reads complete
asynchronously. CXL exploits the same machinery: CXL.cache snoops and
CXL.mem requests ride on PCIe transactions with additional protocol
layers.

**TLP structure.** Every transaction is a Transaction Layer Packet:
3–4 DWORD header (format/type, length, requester/completer IDs, tags,
attributes like "no snoop" or "relaxed ordering") followed by up to
4 KB payload. The data-link layer adds a 12-byte CRC (LCRC) and sequence
numbers for replay on error; the physical layer handles 128b/130b
encoding (Gen3+) so DC balance and enough transitions for clock
recovery are maintained on every lane.

## 27. AXI and AMBA: The On-Chip Side

While PCIe dominates off-chip I/O, the on-chip world is AMBA:

- **AXI4/AXI5**: five independent channels — AW (write address), W
  (write data), B (write response), AR (read address), R (read data) —
  allowing full-duplex operation and multiple outstanding transactions
  per ID. Typical SoC interconnect runs at 1–2 GHz with 64–512-bit data
  buses; latency to a remote slave is ~10–30 cycles, local ~4–8.
- **CHI (Coherent Hub Interface)**: replaces the older ACE/CCI snoop
  fabric for big.LITTLE-class multicore. It is a directory-based coherent
  protocol organized as request nodes, home nodes (directory), and
  subordinate nodes — scalable to dozens of clusters without a single
  broadcast point.
- **NoC meshes**: at the manycore extreme (server CPUs, AI accelerators),
  a packet-switched mesh of routers replaces a single AXI/CHI crossbar.
  Each router has a routing table; packets carry destination IDs; virtual
  channels prevent deadlock. Bandwidth scales linearly with die edge
  length — a 8×8 mesh provides ~8× the bisection bandwidth of a single
  crossbar at a fraction of the area.

**Design trade-off table:**

| Topology | Latency | Bandwidth scaling | Area cost | Typical use |
|---|---|---|---|---|
| Shared bus | Fixed | Poor (contention) | Tiny | Legacy, microcontrollers |
| Crossbar | ~1–2 cycles | Full N×N | Quadratic | Small multicore, SoC fabric |
| Ring | O(N) | O(1) per node | Linear | Small SoCs, some GPUs |
| Mesh NoC | O(√N) hops | Linear with nodes | Moderate | Server CPUs, AI chips |
| Hierarchical | Mixed | Clustered | Moderate | big.LITTLE, chiplets |

## 28. CXL Protocol Stack Detail

CXL 3.x sits *on top of* PCIe physical and data-link layers and adds its
own transaction/mem protocol:

- **CXL.io**: pure PCIe semantics — no coherence, no new capability.
  Used for everything that worked before.
- **CXL.cache**: device (e.g., GPU, FPGA, smart NIC) can hold *host*
  memory in its cache; the host must snoop/invalidate device-cached
  lines. Think of the device as a big, slow, coherent cache agent.
- **CXL.mem**: device *provides* memory (memory expander, pooled DRAM)
  that the host accesses with load/store semantics. The device is a
  memory endpoint; host-issued reads/writes reach it over the PCIe link
  at roughly DRAM-controller latency plus ~100–200 ns of protocol/PHY
  overhead — about 2–3× local DRAM latency.

CXL 3.0 added **multi-level switching** (memory can be reached through
switch hierarchies like PCIe devices are) and **fabric capabilities** —
pooled memory shared across hosts with fabric-attached managers.

## 29. Worked Example: Why GPUs Need NVLink

Take an 8-GPU training node. Model-parallel all-reduce moves roughly
`2 × (N−1)/N × message_size` bytes per GPU per step. For a 10 GB gradient
sync at 900 GB/s NVLink bisection bandwidth, the link time is ~11 ms;
over PCIe 5.0 x16 (~55 GB/s real bidirectional) it would be ~180 ms — a
16× difference. Since training is communication-bound at large scale,
the interconnect choice directly determines scaling efficiency. This is
why NVIDIA integrates NVLink-C2C between Grace CPU and H100 GPU (900
GB/s coherent), why AMD built Infinity Fabric into the same package, and
why UALink exists — to give non-NVIDIA silicon a comparable coherent GPU
fabric.

## 30. Further Exercises

29. Compute the PCIe Gen5 x16 bandwidth in GB/s both directions and
    explain why a GPU vendor might choose x16 Gen6 over 2× x8 Gen5.
30. A NoC mesh is 6×6 routers. Estimate bisection bandwidth versus a
    3×3 mesh if each router link is 64 GB/s. What latency does a
    corner-to-corner packet see (hops × ~4 ns)?
31. In CXL.mem, a host reads a remote DIMM at ~250 ns vs ~80 ns local.
    For a pointer-chasing workload that is 50% cache-missing random
    reads, estimate the slowdown; for a streaming workload, why is it
    much smaller?
32. Trace a PCIe read transaction: which message types appear on the
    wire (MRd → CplD) and which layers add headers at each step?
