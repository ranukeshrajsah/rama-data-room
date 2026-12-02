---
id: memstor-006
title: Paging and Segmentation
domain: memory_and_storage
subdomain: memory_management
abstract: The two fundamental address-mapping techniques — paging (fixed-size blocks, page tables, demand paging) and segmentation (variable-size regions, segment descriptors) — their historical development, hardware implementation, and relative strengths in modern systems.
keywords: [paging, segmentation, page table, segment descriptor, demand paging, address space, memory management]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Tanenbaum, Modern Operating Systems", "Intel SDM Vol. 3A", "Silberschatz, Galvin & Gagne"]
evidence_class: widely_accepted_practice
related: ["memstor-004", "memstor-005", "memstor-013"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/16_MEMORY_AND_STORAGE/06_paging_and_segmentation.md
document_type: document
last_reviewed: 2026-11-25
---

# Paging and Segmentation

## 1. Introduction

Memory management requires mapping the addresses a program uses to the physical memory that backs them. Two fundamental techniques exist: **paging**, which divides memory into fixed-size blocks (pages) and maps them via page tables; and **segmentation**, which divides memory into variable-size regions (segments) and maps them via segment descriptors. Both have been implemented in hardware and software, and both have influenced modern systems — though paging dominates today, segmentation persists in x86's protected mode and in embedded systems.

This treatise compares the two techniques: their structure, their hardware support, their advantages and disadvantages, and their roles in modern operating systems. It builds on the virtual memory and address translation treatises.

## 2. Paging

### 2.1 Concept

Paging divides the virtual address space into fixed-size pages (typically 4 KB) and the physical memory into fixed-size frames of the same size. A page table maps each virtual page to a physical frame. The page table is indexed by the virtual page number (VPN) and contains the physical page frame number (PFN) plus flags (present, read/write, user/supervisor, accessed, dirty, NX).

Paging eliminates external fragmentation: because all pages are the same size, any free frame can be allocated to any page. It also enables demand paging — pages are loaded only when first accessed — and copy-on-write for efficient fork.

### 2.2 Page table structures

Early systems used *linear* page tables: one entry per virtual page, indexed directly by VPN. For a 32-bit address space with 4 KB pages, that's 1M entries × 4 bytes = 4 MB per process — too much for many processes.

Modern systems use *multi-level* page tables: the VPN is split into multiple indices, each indexing a level of the table. Only levels that are actually used are allocated, so sparse address spaces don't waste memory. For x86-64 4-level paging: PML4 → PDPT → PD → PT, with each level a 4 KB table of 512 entries.

Other structures:
- **Inverted page tables**: one entry per physical frame, mapping to the virtual page. Saves memory for large address spaces but makes translation slow (requires hash lookup).
- **Hashed page tables**: hash the VPN to find the PTE. Efficient for sparse spaces but complex to implement.
- **Radix trees**: used in some systems (e.g., Linux's `page` structure) for efficient lookup and iteration.

### 2.3 Demand paging

Paging enables *demand paging*: pages are not loaded until first accessed. When a process accesses an unmapped page, a page fault occurs; the OS loads the page from backing store (file or swap) and updates the PTE. This allows programs to have virtual footprints larger than physical memory and to start quickly (only load what's needed).

### 2.4 Page replacement

When physical memory is exhausted, the OS must choose which pages to evict. Common algorithms:

- **FIFO**: evict oldest page. Simple but can evict hot pages.
- **LRU**: evict least-recently-used. Requires tracking access order.
- **Clock**: approximates LRU with a circular list and reference bits.
- **Working set**: evict pages outside the working set.

Modern OSes use sophisticated policies: Linux's `kswapd` with active/inactive lists, Windows's standby/modified lists, macOS's compressor.

### 2.5 Advantages and disadvantages

**Advantages**:
- Fixed-size pages eliminate external fragmentation.
- Demand paging enables oversubscription and fast startup.
- Copy-on-write enables efficient fork.
- Simple hardware support (page table walk).

**Disadvantages**:
- Internal fragmentation: last page of a segment may be partially used.
- Page table overhead: multi-level tables consume memory.
- TLB misses are expensive (page table walk).
- No inherent protection between segments (all pages have same permissions).

## 3. Segmentation

### 3.1 Concept

Segmentation divides the address space into variable-size regions called *segments*, each representing a logical unit (code, data, stack, etc.). Each segment has a base address and a limit (size). A segment descriptor table contains descriptors for each segment, and a segment register (or selector) points to the current segment's descriptor.

A logical address is a pair (segment selector, offset). The MMU adds the segment's base to the offset and checks that the offset is within the limit. If not, a fault is raised.

### 3.2 Segment descriptor table

The descriptor table (GDT on x86, or a similar structure on other architectures) contains entries like:

- **Base address**: starting physical address of the segment.
- **Limit**: size of the segment.
- **Access rights**: read/write/execute permissions.
- **Type**: code/data/system segment.
- **DPL** (Descriptor Privilege Level): ring level (0–3 on x86).

On x86, the GDT (Global Descriptor Table) holds system and user segments; the LDT (Local Descriptor Table) holds per-process segments. Segments are selected via segment registers (CS, DS, SS, ES, FS, GS) which contain a selector (index into GDT/LDT + RPL).

### 3.3 Segmentation in x86

x86's protected mode uses segmentation for privilege isolation: each privilege level (ring 0–3) has its own code and data segments, and the segment's DPL determines access rights. However, modern x86-64 uses *flat segmentation*: all segments have base 0 and limit 4 GB (or the full address space), effectively disabling segmentation for user code. Segmentation remains for kernel code and for compatibility with 32-bit protected mode.

ARM doesn't use segmentation; it relies entirely on paging for memory management. RISC-V also uses paging only.

### 3.4 Advantages and disadvantages

**Advantages**:
- Logical grouping: segments represent program structure (code, data, stack).
- Protection: each segment has its own permissions.
- Sharing: segments can be shared between processes.
- No internal fragmentation (variable size).

**Disadvantages**:
- External fragmentation: variable-size segments can leave holes.
- Complex allocation: finding free space for variable-size segments is hard.
- No demand paging (unless combined with paging).
- Limited by descriptor table size.

## 4. Comparison

| Feature | Paging | Segmentation |
|---|---|---|
| Unit size | Fixed (4 KB typical) | Variable |
| Fragmentation | Internal only | External |
| Protection | Per-page permissions | Per-segment permissions |
| Demand paging | Yes | No (unless combined) |
| Hardware complexity | Page table walk | Segment descriptor lookup |
| Modern usage | Dominant | Rare (x86 legacy) |

## 5. Combined Paging and Segmentation

Historically, some systems combined both: segmentation for logical organization and paging for physical mapping. For example, early x86 systems used segmentation for the logical address space and paging for the physical mapping. The logical address (segment:offset) is first translated to a linear address (base + offset), then the linear address is paged to a physical address.

This combination provides the benefits of both: segmentation's logical grouping and protection, and paging's demand paging and fixed-size allocation. However, it's more complex and is rarely used in modern systems.

## 6. Modern Usage

### 6.1 Paging dominates

All modern mainstream OSes (Windows, Linux, macOS, *BSD, Android, iOS) use paging as the primary memory management mechanism. Segmentation is either absent (ARM, RISC-V) or vestigial (x86-64 flat mode). The reasons:

- Paging's fixed-size pages simplify allocation and eliminate external fragmentation.
- Demand paging is essential for modern workloads.
- Page table structures are well-understood and hardware-supported.
- Segmentation's benefits (logical grouping, protection) can be achieved with paging + page permissions.

### 6.2 Segmentation persists in niche roles

- **x86 protected mode**: kernel code still uses segmentation for ring isolation.
- **Embedded systems**: some microcontrollers use segmentation for memory protection.
- **Historical systems**: Multics, early Unix, and some mainframes used segmentation.

### 6.3 Hybrid approaches

Some systems use segmentation-like abstractions at the OS level (e.g., Linux's `mmap` regions, Windows's `VirtualAlloc` regions) even though the hardware uses paging. These provide logical grouping without hardware segmentation.

## 7. Performance Considerations

### 7.1 Paging performance

Paging's main cost is TLB misses: each miss requires a page table walk (4–5 memory accesses). Mitigations: huge pages, TLB prefetching, software-managed TLB (e.g., Java's large pages).

### 7.2 Segmentation performance

Segmentation's lookup is simpler (add base, check limit) but requires segment register access, which is slower than TLB lookup. On x86, segment register access has a hidden cost (descriptor cache lookup) that's often overlooked.

## 8. Segmentation on x86-64: The Details That Survive

Although 64-bit mode dropped most segmentation, the machinery is still present and still used for a few critical purposes. In 64-bit mode, CS/DS/ES/SS base addresses are treated as zero and limits as ignored for normal data access — segmentation effectively became paging-only for linear-address generation. But FS and GS retain their base registers, and they are load-bearing:

- **TLS (thread-local storage).** The compiler emits `%fs:0x0`-relative accesses for `__thread` variables and `errno`. On Linux x86-64, the TCB (thread control block) sits at the FS base, so `errno` is literally a TLS variable accessed via FS. The kernel sets FS base on context switch (`arch_prctl(ARCH_SET_FS)`).
- **GS for per-CPU data.** The kernel uses GS to point at the current task's `thread_info`/percpu area, swapped in on kernel entry via `swapgs`. User GS is saved/restored around the transition.
- **Legacy segmentation in compat mode.** 32-bit processes still run with real segmentation: the wine emulator and old binaries rely on FS/GS for TLS, and `modify_ldt` allows user-defined segments.

The GDT/LDT machinery persists because removing it entirely would break ABI compatibility; `lgdt`/`lidt`/`lldt` still execute, and the segment registers still hold selector values even though their bases are ignored in 64-bit mode. Understanding this explains why "segmentation is dead" is only half-true: it is dead for address-space partitioning but alive for TLS and kernel per-CPU access.

## 9. A Paging Worked Example: 4-Level Walk on x86-64

Take virtual address `0x0000_7fff_f000` (a typical stack address). The x86-64 canonical form splits it into indices:

```
47          39 38          30 29          21 20           12 11            0
|    PML4    |    PDPT    |     PD     |     PT     |   offset   |
   bits47-39    bits38-30    bits29-21    bits20-12    bits11-0
```

More precisely: bits [47:39] select the PML4 entry (9 bits), [38:30] the PDPT entry, [29:21] the PD entry, [20:12] the PT entry, [11:0] the page offset. For `0x7fff_f000`: PML4 index = bits 47–39 = `0xFF` region; the kernel populates user PML4 entries only up to the user/kernel boundary (typically index 255 is the highest user entry; index 256+ are kernel).

Each level's entry contains a physical address of the next-level table plus flags. If any level's present bit is clear, the walk stops with a fault. If the PT entry's present bit is set, the physical address = (PTE frame number << 12) | offset. A 2 MB large page skips the PT level (PD entry's PS bit set); a 1 GB page skips PD and PT.

The TLB caches the final virtual→physical mapping tagged by PCID, so steady-state accesses skip all four levels. The paging-structure caches cache the intermediate entries, so even TLB misses often don't touch DRAM for every level — typically only the leaf PTE read reaches memory.

## 10. Why Segmentation Lost: A Design Post-Mortem

Segmentation's failure was not accidental — it had structural problems paging solved:

- **External fragmentation.** Variable-sized segments leave holes; compaction is expensive and often impossible for pinned segments.
- **Growing segments.** The stack and heap grow dynamically; a segment's size is fixed at creation, so growth requires relocation or a max-size reservation that wastes address space.
- **Sharing granularity.** Two processes sharing a library need the same segment layout; with variable segments, shared libraries must be linked at fixed addresses, conflicting with ASLR.
- **Protection granularity.** Segments protect at coarse boundaries; a single segment can't have mixed read/write/execute subregions without paging anyway.

Paging's fixed-size pages eliminate all four problems at the cost of internal fragmentation (up to one page per segment) and page-table overhead — a trade modern systems happily make. The lesson generalizes: fixed-size allocation units simplify everything from memory management to wear leveling in SSDs.

## 11. Linux Deep Dive: Persistent Memory, the Zero Page, and Swap

### 11.1 Persistent memory access modes: Dev DAX vs. FS DAX

Linux exposes persistent memory through two distinct access modes, and the choice determines performance and semantics:

- **Dev DAX** maps the device directly into the process address space with no page cache and no kernel involvement on the access path. A load/store to a DAX mapping goes straight to the memory controller — latency is DRAM-like (~100–300 ns), and the CPU's cache-coherence protocol still applies. The catch: DAX bypasses the page cache entirely, so there is no implicit writeback; the application must use `clwb`/`clflushopt`/`sfence` or NVDIMM flush commands to guarantee durability, and `msync`/`fsync` semantics do not apply the way they do for file mappings.

- **FS DAX** (now largely superseded by dev DAX plus `MAP_SYNC` on ext4/xfs) went through the filesystem, giving POSIX semantics — `mmap` + `msync` durability — at the cost of filesystem overhead on metadata operations. The modern approach is `MAP_SYNC` on a DAX-mounted filesystem: the kernel guarantees that stores are flushed on `msync(MS_SYNC)` and faults are synchronous, giving database-grade durability without giving up the filesystem's namespace and permission model.

The practical rule: applications that manage their own durability (databases with their own WAL) use dev DAX and explicit flush instructions; applications that want POSIX file semantics use `MAP_SYNC` DAX. Both avoid the page cache's writeback throttling, which would otherwise make PMEM writes unpredictably slow under memory pressure — a key reason PMEM does not behave like "just slower DRAM."

### 11.2 The zero page and read-only sharing

Linux exploits paging for a subtle optimization: all read-only anonymous mappings of untouched memory point at a single global zero page. When a process `mmap`s 1 GB anonymously and reads it without writing, every PTE maps to the same physical zero page with read-only permissions. The first write to any page triggers a fault; the kernel allocates a real frame, copies the zeros, and updates the PTE — this is copy-on-write applied to demand-zero pages. The result: a million processes each `mmap`ing large sparse regions share one physical page per untouched region, and physical memory consumption tracks *touched* pages, not *mapped* pages. `MAP_POPULATE` defeats this laziness by pre-faulting all pages at mmap time — useful for latency-critical startup but dangerous for overcommit.

### 11.3 Swap and the page-out path

When physical memory is exhausted, the kernel's kswapd scans LRU lists and selects victim pages to write to swap (or drop if file-backed and clean). Anonymous pages must be written to swap; file-backed clean pages are simply dropped because they can be re-read from the file. The page-out path is where paging's cost becomes visible: a working set larger than RAM + swap produces thrashing — constant fault-in/fault-out — and performance collapses to disk speed. This is why the working-set model from the memory-hierarchy treatise is not just theory: the OS literally cannot keep the working set resident, and the application experiences it as orders-of-magnitude slowdown.

## 12. Exercises

1. **x86 descriptor decode.** Write a decoder for an 8-byte x86 segment descriptor: extract base, limit, type (code/data), DPL, present bit, and granularity. Apply it to entries from a running system's GDT (`sgdt` + dump, or QEMU monitor `info registers`).

2. **Paging walk simulator.** Implement a 4-level walker in Python with configurable page size (4 KB / 2 MB / 1 GB). Populate a synthetic page table and translate a list of addresses, counting memory reads per translation with and without a simulated TLB.

3. **TLS investigation.** Disassemble a function accessing a `__thread` variable on x86-64 Linux and identify the `%fs`-relative addressing. Use `arch_prctl` or read `/proc/self/maps` to find the TCB location.

4. **Segmentation vs. paging fragmentation.** Simulate allocating variable-size segments vs. fixed pages for a workload with mixed sizes; measure external fragmentation (largest free block) over time for both schemes.

5. **huge-page TLB math.** Compute TLB entries needed to map 64 GB with 4 KB vs. 2 MB vs. 1 GB pages. Given a 1536-entry STLB, determine which configurations cause TLB thrashing on a sequential scan.

6. **Zero-page experiment.** `mmap` 1 GB anonymously with `PROT_READ`, read one byte per page, and check `/proc/self/smaps` — the RSS should stay near zero because all PTEs point to the shared zero page. Then write one byte per page and observe RSS jump by ~1 GB. Explain the COW fault path that makes this possible.

7. **Swap-thrash demo.** In a VM with limited RAM and swap enabled, run a program that cycles through a working set slightly larger than RAM. Observe `vmstat`'s `si`/`so` (swap in/out) columns and the collapse in throughput. Reduce the working set below RAM and confirm recovery — this is the empirical signature of the working-set model.

## 13. Conclusion

Paging and segmentation are the two fundamental memory mapping techniques. Paging dominates modern systems due to its simplicity, demand paging support, and fixed-size allocation. Segmentation persists in legacy systems and niche roles but has been largely supplanted by paging + page permissions. Understanding both is essential for systems programming and for appreciating the design decisions that shaped modern operating systems.

## 14. Page Table Entry Layouts in Detail

Every paging architecture encodes the same information in its page table entries (PTEs), but the bit layouts differ. On x86-64, a PTE is 8 bytes and packs a surprising amount of state into 64 bits:

| Bits | Field | Meaning |
|---|---|---|
| 63 | NX | No-execute: page cannot be executed (DEP/NX bit) |
| 62:52 | (ignored / avail) | Available for software or future use |
| 51:12 | PFN | Physical frame number — bits of the physical address above the 12-bit page offset |
| 11 | PAT | Page Attribute Table index for memory type (UC, WC, WT, WB, WP, UC−) |
| 10 | G | Global: exempt from CR3 reloads on context switch |
| 9 | (avail) | Software-available bit |
| 8 | D | Dirty: page has been written since last clear |
| 7 | PS | Page size (in PDE/PDPTE for 2 MB/1 GB pages) |
| 6 | (avail) | Software-available bit |
| 5 | A | Accessed: page has been read or written since last clear |
| 4 | (avail / PKU) | Protection key on some CPUs |
| 3 | PWT | Page-level write-through caching |
| 2 | PCD | Page-level cache disable |
| 1 | RW | Read/write permission (clear = read-only) |
| 0 | P | Present: entry maps a valid frame; clear = not-present fault |

The A and D bits are performance features: the CPU sets them in hardware on first access/write, and the OS uses them for LRU-style page replacement without software bookkeeping. The G bit is subtle but important — global pages (typically kernel pages shared across all processes) survive CR3 reloads, so the kernel's hot pages don't evict TLB entries on every context switch. On a 4-level walk the hardware caches intermediate entries in "paging-structure caches," so a TLB miss on a warm table typically costs one DRAM read for the leaf PTE, not four.

ARM64 takes a different approach: its VMSAv8-64 format uses configurable translation granule sizes (4 KB, 16 KB, or 64 KB) and up to 4 levels (L0–L3), with TCR_EL1 controlling the input/output address sizes. The block/page descriptor layouts differ, but the same fields exist — access permissions, shareability/inner-outer cacheability attributes, the contiguous bit for 16 KB/64 KB granules, and hardware-managed AF/DBM bits analogous to A/D. RISC-V Sv39/Sv48/Sv57 are simpler still: no accessed/dirty hardware bits (software must track them or rely on page-fault-based schemes), and permission bits reduced to a user/supervisor flag plus R/W/X.

## 15. Worked Example: Demand Paging Fault Sequence

Consider a process executing `mov rax, [rbx]` where `[rbx]` is a not-present anonymous page. The full kernel path:

1. **TLB miss → page walk.** The MMU walks PML4→PDPT→PD→PT. Suppose the PTE exists but P=0 (a demand-zero page). The MMU raises #PF with error code bits: P=0, W/R=0, U/S=1.
2. **Trap entry.** The CPU switches to the kernel stack (via TSS.RSP0 on x86), saves registers, and vectors through the IDT to the page-fault handler.
3. **VMA lookup.** `do_page_fault` → `find_vma` locates the VMA containing `rbx`. If no VMA exists, it's a segmentation-style fault → SIGSEGV. If the VMA exists but the fault violates permissions (e.g., write to PROT_READ), also SIGSEGV.
4. **Allocation.** For anonymous memory, the kernel allocates a zeroed frame (or takes one from the per-cpu page cache), zeroes it, and maps it. For file-backed pages, it initiates I/O to read the page from the backing file — possibly waiting on the disk.
5. **PTE install.** The PTE is updated: PFN installed, P=1, RW per VMA flags, NX per VMA exec flag, U/S per VMA, A=1. The accessed bit is set; the dirty bit set on write faults.
6. **TLB shootdown.** If other CPUs might have stale TLB entries for this address (rare for not-present pages, common for COW), an IPI-based shootdown invalidates them.
7. **Return.** `iret`/`eret` resumes the faulting instruction, which now succeeds.

For a file-backed page the same sequence inserts a `struct page` into the page cache and may return to userspace while I/O is pending — the fault handler sleeps, the readahead daemon may have already fetched surrounding pages, and on I/O completion the page is marked uptodate and the faulting task woken. This is why sequential file access is fast: the first fault pulls in a cluster of pages (Linux default readahead window grows from 128 KB up to several MB on sequential streams).

## 16. Segmentation in the Multics Lineage

Worth noting for historical completeness: Multics (1969) pioneered segmented virtual memory where segments were *first-class objects* — named, shareable, with ACLs, and swappable independently. A segment could be up to 1 MB (2^20 words) and the address space had 2^18 segments. Multics influenced x86 segmentation directly, which is why Intel's protected mode inherited the ring/DPL model. The key difference from paging: a Multics segment was an object in its own right with a name in the directory hierarchy, whereas a "segment" in x86 is merely a base+limit pair resolved through a selector. When x86-64 dropped meaningful segmentation, it effectively adopted the Multics insight that object-level protection is better served by page permissions plus the OS's own namespace — the thing Multics had to build hardware to achieve, modern systems get from the filesystem layer.
