---
id: os-009
title: OS Memory Management
domain: operating_systems
subdomain: memory_management
abstract: The OS mechanisms for managing memory — allocation, deallocation, virtual memory, page replacement, memory-mapped files, shared memory, and the interplay between the OS and hardware (MMU, TLB, page tables).
keywords: [memory management, virtual memory, page replacement, malloc, free, mmap, shared memory, page fault, memory allocator]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Silberschatz, Galvin & Gagne, Operating System Concepts", "Linux kernel documentation, mm", "glibc malloc documentation"]
evidence_class: widely_accepted_practice
related: ["os-003", "memstor-004", "memstor-005", "memstor-006"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/17_OPERATING_SYSTEMS/09_os_memory_management.md
document_type: document
last_reviewed: 2026-11-25
---

# OS Memory Management







## 1. Introduction

Memory management is the OS function that allocates memory to processes, manages virtual memory, handles page faults, and reclaims memory. It's fundamental to multitasking: the OS must allocate memory efficiently, provide isolation between processes, and reclaim memory when processes terminate. Memory management interacts closely with hardware (MMU, TLB, page tables) and with the storage subsystem (swap, page cache).

This treatise covers OS memory management: allocation strategies, virtual memory, page replacement, memory-mapped files, shared memory, and the interplay between OS and hardware. It builds on the memory hierarchy and virtual memory treatises and complements the processes and threads treatise.

## 2. Memory Allocation

### 2.1 Static allocation

Static allocation assigns memory at compile time or program load time. The program's memory requirements are fixed; the OS allocates a contiguous block of memory for the entire program. This is simple but inflexible — can't handle dynamic memory needs.

### 2.2 Dynamic allocation

Dynamic allocation assigns memory at runtime as needed. The program requests memory (malloc, new) and releases it (free, delete) as needed. The OS manages the allocation.

**User-space allocators**: malloc/free (glibc), tcmalloc (Google), jemalloc (Facebook). These manage memory in user space, requesting large blocks from the OS (via mmap or brk) and suballocating to the program.

**Kernel allocators**: kmalloc/kfree (Linux), ExAllocatePool (Windows). These manage kernel memory.

### 2.3 Allocation strategies

**First-fit**: allocate the first free block that's large enough. Fast but can fragment memory.

**Best-fit**: allocate the smallest free block that's large enough. Reduces fragmentation but slower.

**Worst-fit**: allocate the largest free block. Leaves larger blocks for future allocations.

**Buddy system**: allocate memory in powers of two; split blocks as needed. Efficient for kernel allocation.

**Slab allocator**: allocate objects of the same size from pre-allocated slabs. Efficient for kernel objects.

## 3. Virtual Memory

### 3.1 Virtual memory overview

Virtual memory provides each process with a private, contiguous address space, decoupling virtual addresses from physical memory. The OS maps virtual pages to physical frames via page tables; the MMU performs translation on every memory access.

**Benefits**:
- **Isolation**: each process has its own address space.
- **Protection**: page permissions prevent unauthorized access.
- **Oversubscription**: programs can have virtual footprints larger than physical memory.
- **Sharing**: multiple processes can share the same physical pages (shared libraries, shared memory).

### 3.2 Demand paging

Pages are loaded only when first accessed (demand paging). When a process accesses an unmapped page, a page fault occurs; the OS loads the page from backing store (file or swap) and updates the page table.

**Page fault types**:
- **Minor fault**: page is in page cache or swap; map it and retry.
- **Major fault**: page must be read from disk; schedule I/O and block.
- **Invalid access**: page is not mapped; deliver SIGSEGV.

### 3.3 Page replacement

When physical memory is exhausted, the OS must choose which pages to evict. Common algorithms:

![Empirical scaling: O(n) vs O(n log n) vs O(n²) timings](assets/big_o.png) <!-- asset:cs_main-big_o.png -->

![Sorting algorithm timing comparison (simulated)](assets/sort_scaling.png) <!-- asset:cs_main-sort_scaling.png -->

- **FIFO**: evict oldest page.
- **LRU**: evict least-recently-used.
- **Clock**: approximate LRU with reference bits.
- **Working set**: evict pages outside working set.

Modern OSes use sophisticated policies: Linux's `kswapd` with active/inactive lists, Windows's standby/modified lists.

### 3.4 Swap

Swap is a dedicated partition or file on disk used to store evicted pages. When physical memory is exhausted, dirty anonymous pages are written to swap; on access, they're read back. Swap is slow (disk I/O) and should be minimized.

## 4. Memory-Mapped Files

### 4.1 mmap

`mmap()` maps a file into the process's address space. The file's contents are accessible as memory; reads/writes to the mapped region are reflected in the file. mmap is used for:

- **Large files**: avoid loading entire file into memory.
- **Shared memory**: multiple processes can map the same file for shared access.
- **Persistent data**: data survives process termination.

### 4.2 Shared memory

Shared memory allows processes to share a memory region. On Unix/Linux, this is done via `shmget()`/`shmat()` or `mmap()` with `MAP_SHARED`. Shared memory is the fastest IPC but requires synchronization.

## 5. Memory Protection

### 5.1 Address space isolation

Each process has its own address space; processes can't access each other's memory. This is enforced by page table permissions (user/supervisor bit) and by the MMU.

### 5.2 Page permissions

Pages have permissions: read, write, execute. The OS sets these permissions to protect code (read-only, executable), data (read-write, non-executable), and stack (read-write, non-executable). This prevents buffer overflows and other attacks.

### 5.3 Guard pages

Guard pages are unmapped pages placed around stack or heap to detect overflow. Accessing a guard page causes a page fault (SIGSEGV).

## 6. Memory Management in Modern OSes

### 6.1 Linux

Linux uses a sophisticated memory management system:
- **Virtual memory**: 4-level or 5-level page tables, demand paging, copy-on-write.
- **Page replacement**: `kswapd` daemon with active/inactive lists, swappiness parameter.
- **Memory cgroups**: limit memory usage per cgroup (container).
- **Transparent huge pages**: automatically promote aligned 2 MB regions.
- **KSM**: kernel samepage merging for deduplication.

### 6.2 Windows

Windows uses a similar system:
- **Virtual memory**: demand paging, copy-on-write.
- **Page replacement**: standby/modified page lists.
- **Working set trimming**: trim working sets when memory pressure is high.
- **Large pages**: support for 2 MB and 1 GB pages.

### 6.3 macOS

macOS uses a Mach-based VM system:
- **Virtual memory**: demand paging, copy-on-write.
- **Compressed memory**: compress pages instead of swapping.
- **Unified buffer cache**: file data cached in the same pool as anonymous pages.

## 7. Performance Considerations

### 7.1 TLB misses

TLB misses are expensive: a page table walk takes 4–5 memory accesses (~200–500 cycles). For large working sets, TLB misses can dominate. Mitigations: huge pages, TLB prefetching, software-managed TLB.

### 7.2 Page fault handling

Page faults are handled in software and can be costly: a major fault involves disk I/O (milliseconds). Applications can reduce faults by prefaulting, using `mlock`, or using huge pages.

### 7.3 NUMA and page placement

In NUMA systems, memory is attached to specific nodes. Accessing remote memory is slower. The OS's first-touch policy places pages on the node of the thread that first accesses them; explicit policies can control placement.

## 8. Conclusion

OS memory management is a fundamental OS function that allocates memory, manages virtual memory, and provides protection. Understanding allocation strategies, virtual memory, page replacement, and memory protection is essential for systems programming and performance tuning. The treatises that follow examine file systems, device drivers, I/O, and other OS components in detail.

## 9. Allocator Internals: Buddy System, Slabs, and Malloc Arenas

The brief survey of allocation strategies in Section 2 hides substantial engineering detail. This section unpacks the three allocator families that dominate real systems: the buddy allocator used by the kernel, slab allocators used for fixed-size kernel objects, and general-purpose user-space allocators such as glibc `malloc`.

### 9.1 The buddy system in detail

The buddy allocator manages a block of memory of size $2^k$ bytes by recursively splitting blocks in half. A block of size $2^i$ has exactly one "buddy": the adjacent block of the same size that was formed when their parent was split. The invariant that makes the allocator efficient is that any two buddies can be merged in $O(1)$ time to reconstruct the parent block, because the parent's address is simply the buddy's address with the low-order bit cleared (equival or $addr \mathbin{\&} \sim (size{-}1)$).

**Worked example.** Suppose a 64 KiB region is managed as a single block, and requests arrive for 8 KiB, 8 KiB, and 4 KiB:

1. Request 8 KiB: the 64 KiB block splits into 32+32; one 32 splits into 16+16; one 16 splits into 8+8. Allocate one 8 KiB block. Free list now holds blocks of size 8, 16, 32 KiB.
2. Request 8 KiB: take the remaining 8 KiB block from the split — no further splitting needed.
3. Request 4 KiB: take an 8 KiB block, split it into 4+4, allocate one 4 KiB block, keep the other on the 4 KiB free list.

When the first 8 KiB block is freed, the allocator checks its buddy (the second 8 KiB block). If the buddy is free, they merge back into a 16 KiB block, which is then checked against its own buddy, and so on up the tree — a cascade of merges costing $O(\log n)$ pointer operations.

The Linux kernel uses a variant of this scheme: the page allocator (`mm/page_alloc.c`) maintains per-order free lists for orders 0 through 10 (4 KiB pages through 4 MiB blocks on 4 KiB-page systems) inside each zone. Because buddy blocks are power-of-two aligned, fragmentation is bounded — the worst-case external fragmentation for a request of size $2^i$ is limited, though internal fragmentation (rounding a 5 KiB request up to 8 KiB) is the price paid.

### 9.2 Slab allocators

Kernel code allocates millions of small objects of a handful of types: `task_struct`, `inode`, `dentry`, `file`. Allocating these one at a time through the page allocator would waste memory (each `task_struct` is ~9 KiB but a page is 4 KiB) and would scatter objects across memory, hurting cache locality. Slab allocators solve both problems.

A slab allocator maintains, per object type, one or more **slabs** — contiguous runs of pages carved into equal-sized slots. Each slab has a freelist of its free slots. Allocation is: pop a slot off the current partial slab's freelist (or grab a fresh slab). Deallocation is: push the slot back onto its slab's freelist. Both operations are $O(1)$ and produce tightly packed, cache-friendly object placement.

Key refinements:

- **Per-CPU caches.** The hottest path in a kernel allocator is per-CPU: each CPU keeps a small array of free objects for each type, refilled from the shared slab in batches. This avoids lock contention entirely for the common case. Linux's SLUB allocator (the current default; SLAB is the older variant) uses per-CPU `kmem_cache_cpu` structures with `c->freelist` pointers.
- **Slab coloring.** Objects of the same type allocated consecutively would all map to the same cache-set offsets, causing conflict misses. Coloring shifts successive slabs' object offsets by a prime stride so that consecutive allocations land in different cache sets.
- **Constructor/destructor functions** initialize and tear down objects, and **debugging fields** (red zones, poison patterns) can be enabled per-cache at boot.

The trade-off: slab allocators cannot satisfy arbitrary-size requests — the object size is fixed per cache — so they complement rather than replace the page allocator. Kernel code typically allocates pages from the buddy system and carves fixed-size objects from slabs.

### 9.3 glibc malloc and user-space arenas

User-space allocators face a harder problem than the kernel: programs request arbitrary sizes at arbitrary times, and the allocator cannot know future requests. glibc's `malloc` uses a hybrid strategy:

- **Small requests (< 1 KiB, the `M_MMAP_THRESHOLD` region aside)** are served from **bins** inside a `malloc_state` arena: fastbins for sizes ≤ 88 bytes (LIFO singly-linked lists), smallbins (doubly-linked, size-sorted, for ≤ 1008 bytes), and unsorted/large bins for bigger blocks. Requests are rounded up to 16-byte alignment; each chunk carries an 8-byte header with size and flag bits (`PREV_INUSE`, `IS_MMAPPED`, `NON_MAIN_ARENA`).
- **Large requests** are satisfied directly with `mmap`, which the kernel can reclaim without involving the heap.
- **Arenas and locks.** glibc historically used a single global arena protected by a mutex — a scalability bottleneck on multi-core machines. Modern glibc creates up to `8 × ncpu` arenas, each with its own `malloc_state` and heap (obtained via `brk` or `mmap`). Threads attach to arenas round-robin; contention drops dramatically, at the cost of per-arena fragmentation.
- **Free-chunk coalescing.** Adjacent free chunks merge to limit fragmentation; boundary tags (the `size` field of the next chunk) let the allocator find the previous chunk in $O(1)$.

`tcmalloc` (Google) and `jemalloc` (Facebook/FreeBSD) take different approaches — thread-local caches with per-size-class freelists and aggressive return of memory to the OS — and are often drop-in replacements for glibc `malloc` in server workloads. The choice matters: allocator behavior can dominate the runtime of allocation-heavy benchmarks, and pathological fragmentation from a bad fit policy can inflate RSS by 2–3×.

### 9.4 Fragmentation, quantified

Two distinct pathologies appear in every allocator:

- **Internal fragmentation**: a request of size $s$ consumes a block of size $\lceil s \rceil$ under the allocator's granularity. Buddy allocators round to powers of two; slab allocators round to slot size. Worst case is nearly 2× waste.
- **External fragmentation**: total free memory is sufficient but no single contiguous block fits the request. First-fit tends to leave many small unusable slivers at the front of the heap; best-fit leaves tiny remainders everywhere. The classic demonstration is allocating alternating sizes $A, B, A, B, \ldots$ then freeing all the $A$ blocks: every $B$ block is now surrounded by free space too small to merge.

Compaction — physically moving allocated blocks to defragment — is cheap for some systems (a copying garbage collector does it implicitly for heap objects) but impossible for the kernel page allocator, which is why buddy systems bound external fragmentation by construction rather than eliminating it.

## 10. Address Translation Walkthrough

Section 3 described virtual memory at a high level. This section traces a single memory access through the x86-64 four-level page-table machinery to make the costs concrete.

### 10.1 The page-table walk

An x86-64 virtual address is 48 bits (in 4-level paging): bits 47:39 select the **PML4** entry, bits 38:30 the **PDPT** entry, bits 29:21 the **PD** entry, and bits 20:12 the **PT** entry; bits 11:0 are the page offset within the 4 KiB page. Each level is a 512-entry table of 8-byte entries, so each table occupies exactly one 4 KiB page. A fully populated page table for one process occupies $512 \times 4$ KiB pages ≈ 8 MiB of page tables — itself stored in memory and itself pageable.

Each entry contains a 40-bit physical page-frame number plus flag bits: `Present`, `Read/Write`, `User/Supervisor`, `Write-Through`, `Cache-Disable`, `Accessed`, `Dirty`, and optionally `NX` (execute-disable). A walk proceeds as follows:

1. CPU computes `PML4_base + (vpn \gg 39) \times 8` and reads the entry from memory (or hits in the TLB).
2. If `Present=0`, a page fault is raised — the walk stops.
3. Otherwise the entry's PFN gives the next table's base; repeat for PDPT, PD, PT.
4. The final entry's PFN is shifted left 12 and OR'd with the page offset to produce the physical address.
5. The `Accessed` bit is set; on writes the `Dirty` bit is set — the CPU must perform a read-modify-write on the PTE, which is why page tables live in cacheable memory and why write-combining matters.

A cold TLB miss therefore costs **four dependent memory loads** (each ~80–100 ns on DDR4, more on NUMA remote nodes), roughly 300–500 cycles — versus ~1 cycle for a TLB hit. This asymmetry is why TLB miss rates, not raw memory bandwidth, often dominate server workloads with large footprints.

### 10.2 Page-fault handling, step by step

When a walk hits a non-present PTE, the CPU raises `#PF` with an error code recording the access type (read/write/instruction-fetch) and protection-violation vs. not-present. The kernel's fault handler (`do_page_fault` on Linux) then:

1. **Validates the address.** Looks up the virtual address in the process's VMA tree (`mm->mmap`, an interval red-black tree). If no VMA covers it → `SIGSEGV`. If the VMA exists but permissions deny the access → `SIGSEGV` with `SEGV_ACCERR`.
2. **Classifies the fault.** Anonymous private VMA → demand-zero page; file-backed VMA → read the page from the backing file (via the page cache) or CoW a shared page; swap entry → schedule swap-in.
3. **Allocates a frame.** The buddy allocator supplies a free page (possibly after `kswapd` reclaims one).
4. **Fills the frame.** For demand-zero, zero it (or map the shared zero page for reads); for file-backed, initiate or complete the read; for CoW, copy the parent's page.
5. **Installs the PTE** and invalidates the TLB entry for that address (`invlpg`), then returns to user mode. The faulting instruction re-executes and now succeeds.

The expensive path — a **major fault** requiring disk I/O — can take milliseconds and involves putting the task to sleep, scheduling I/O, waking on completion, and re-faulting. This is why databases `mlock` hot pages and why `MAP_POPULATE` / `madvise(MADV_WILLNEED)` exist: they convert demand faults into eager I/O overlapped with other work.

### 10.3 TLB reach and huge pages

TLB "reach" is `entries × page size`. A modern server core has ~1536 L2 TLB entries for 4 KiB pages → reach ≈ 6 MiB. A workload touching 64 GiB of distinct pages thrashes the TLB continuously. Two mitigations:

- **Huge pages.** A 2 MiB page (PD-level entry, `PS=1`) covers 512× more memory per TLB entry; 1 GiB pages cover 262,144×. x86-64 supports both. Trade-off: internal fragmentation — a 3 MiB allocation wastes 1 MiB inside a 4 MiB-aligned huge page unless THP compaction is used.
- **Software TLB / page-table caching.** Some architectures (notably older SPARC, and GPUs) expose software-managed TLBs; even on x86-64, the kernel's `mmu_gather` batching of TLB shootdowns matters on multi-core unmap storms.

## 11. Page Replacement in Depth

Section 3.3 listed replacement policies by name. This section develops the theory and the Linux implementation.

### 11.1 The optimal benchmark: Belady's algorithm

**Theorem (Belady, 1966).** For a fixed reference string and fixed number of frames $k$, the optimal offline replacement policy evicts the page whose next use is farthest in the future (or never). This MIN algorithm minimizes the number of page faults over all possible policies.

*Proof sketch.* Exchange argument: suppose an optimal algorithm $A$ evicts page $p$ at time $t$ while page $q$ is used sooner. Swap the decisions — keep $p$, evict $q$ instead. The swap cannot increase faults: between $t$ and $q$'s next use, $q$ is needed only at that later point, at which point evicting $q$ (as $A$ would have eventually) incurs at most the same fault. Repeating yields an optimal policy that at every step evicts the farthest-future page. $\blacksquare$

MIN is unimplementable (it needs future knowledge), but it provides the benchmark for evaluating real policies and for proving bounds. A classic result: **LRU is at most $k$ times worse than optimal** in the worst case for demand paging? — the precise known bound is that LRU's fault count can exceed MIN's by an unbounded factor on adversarial strings, though for many practical distributions LRU performs within a small constant of optimal.

### 11.2 LRU mechanics and costs

True LRU requires ordering pages by recency. Implementations:

- **Timestamp counters**: each page records last-access time; eviction scans for the minimum — $O(n)$ per fault.
- **Linked list**: move-to-front on access — $O(1)$ per access but every memory access now touches a lock-protected list, which is prohibitive at hardware speed.
- **Counter-based approximation**: store a small "age" counter per page.

Because hardware cannot maintain exact LRU cheaply, real systems approximate it. The **clock algorithm** (second chance) keeps a circular list of pages each with a reference bit; the hand sweeps, clearing bits and evicting the first page whose bit is still 0. This approximates LRU within a factor related to list length and gives $O(1)$ amortized behavior with only one bit per page.

### 11.3 Working-set and frequency models

- **Working set model** (Denning): a process's working set is the set of pages it will reference in the near future; the OS estimates it from recent references. Page faults spike when the working set exceeds available frames — the "thrashing" regime. The model predicts fault rate as a function of allocation size: faults ≈ 0 below the working-set size, then rise sharply.
- **Frequency-based policies** (LFU, ARC): count references per page. ARC (Adaptive Replacement Cache, Megiddo & Modha) maintains two LRU lists — one for pages seen once recently, one for pages seen at least twice — and adaptively sizes them, giving scan resistance that pure LRU lacks. Linux's page cache evolution moved in similar directions.

### 11.4 Linux's actual policy

Modern Linux (post-2.6.28, the "refault distance" era and later per-memcg LRU) works roughly as follows:

1. Every LRU-managed page sits on one of two lists per node: **inactive** (referenced once) or **active** (referenced again while on inactive). Reclaim scans inactive first, promoting survivors to active — a cheap approximation of frequency.
2. Anonymous pages get their own LRU pair, separate from file-backed pages, because anonymous pages must be swapped (expensive, usually useless) while file pages can be re-read cheaply. The `vm.swappiness` parameter (0–200) controls the relative reclaim pressure between them.
3. **kswapd** is a kernel thread that reclaims in the background when free memory drops below `min_free_kbytes` watermarks; direct reclaim runs synchronously in the faulting process when kswapd can't keep up — direct reclaim is a major source of tail latency in memory-pressure incidents.
4. **MGLRU** (Multi-Gen LRU, merged ~6.1) adds generation buckets to better handle large scans and protect hot pages.

Windows uses a different vocabulary — standby and modified lists, working-set trimming — but the same ideas: separate hot/cold classification, background reclaim, and hysteresis to avoid thrash.

## 12. Copy-on-Write, Overcommit, and mlock

### 12.1 Copy-on-write (CoW)

`fork()` would be prohibitively expensive if it copied the entire address space: a 2 GiB process would double memory use and take hundreds of milliseconds. Instead, fork marks all PTEs read-only and shares the physical frames; on the first write to a shared page, the fault handler allocates a new frame, copies the page, updates the faulting process's PTE to point at the copy with write permission, and resumes. Read-shared pages (code, libraries) never get copied at all.

CoW also powers `MAP_PRIVATE` file mappings and the zero page: a read from a demand-zero anonymous page can map the single shared zero page read-only until the first write triggers allocation.

### 12.2 Overcommit heuristics

`malloc(1 TB)` "succeeds" on Linux because the kernel does not eagerly back anonymous memory — it promises virtual space and faults in frames on touch. Two modes:

- **Heuristic overcommit** (default): allow obviously-insane allocations to fail but permit large ones; the OOM killer is the backstop.
- **Strict overcommit** (`vm.overcommit_memory=2`): refuse allocations exceeding `swap + ram × overcommit_ratio`.

Overcommit makes "memory exhaustion" a deferred, potentially system-wide event — the OOM killer scores processes by badness (roughly `rss + page-table size` weighted by age and `oom_score_adj`) and kills the worst. Containers rely on cgroup limits plus `memory.oom_control` to scope this per-container.

### 12.3 mlock and mlockall

`mlock(addr, len)` pins pages so the kernel cannot reclaim or swap them; `mlockall(MCL_CURRENT|MCL_FUTURE)` extends this to future mappings. Use cases: cryptographic key material, real-time buffers, databases pinning buffer-pool pages. Costs: pinned pages are unavailable to reclaim — a process can pin itself (or the system) into OOM. `mlock` limits are governed by `RLIMIT_MEMLOCK` and per-cgroup settings.

## 13. Worked Example: Allocator Trace

Consider a toy buddy allocator over 64 KiB with 4 KiB minimum blocks and requests $A{=}8$K, $B{=}4$K, $C{=}8$K, $D{=}4$K:

- $A$: split 64→32+32→16+16→8+8; allocate at offset 0. Free: {8@8, 16@16, 32@32} (sizes@offset).
- $B$: take 8@8, split to 4+4, allocate 4@8. Free: {4@12, 16@16, 32@32}.
- $C$: smallest sufficient block is 16@16 → split to 8+8, allocate 8@16. Free: {4@12, 8@24, 32@32}.
- $D$: allocate 4@12. Free: {32@32}.
- Free $B$ (4@8): buddy 4@12 is now free (D freed earlier? assume freed) → merge to 8@8; buddy 8@16 is allocated → stop. Free: {8@8, 32@32}.
- Free $A$ (8@0): buddy 8@8 free → merge 16@0; buddy 16@16's descendant — 8@16 free, 8@24 free → merge to 16@16, then 32@0 vs 32@32... continuing upward eventually restores the full 64 KiB block.

This trace shows both the $O(1)$-ish merge path and why freeing in address order (as in the trace) is the common fast case.

## 14. Exercises

1. **Buddy allocator.** Prove that a buddy allocator over $2^k$ bytes can always satisfy a request for $2^i$ bytes with at most $k - i + 1$ splits, and that the merge cascade on free is bounded by $O(k)$.
2. **TLB math.** A system has a 2048-entry fully associative TLB for 4 KiB pages and a 32-entry STLB for 2 MiB pages. A workload randomly touches pages in a 1 GiB region. Estimate the TLB miss rate for 4 KiB vs 2 MiB pages.
3. **Clock algorithm.** Simulate the clock algorithm (reference bit, single hand) on the string `1 2 3 4 1 2 5 1 2 3 4 5` with 3 frames. Count faults; compare with FIFO and Belady MIN.
4. **Page-fault classification.** For each fault type (minor file-backed, major swap-in, CoW write, invalid access), state which handler path runs and whether the faulting instruction is re-executed or the process is signaled.
5. **LRU vs. LFU.** Construct a reference string where LRU performs badly but LFU performs well, and vice versa.
6. **CoW accounting.** A process `fork`s; parent and child each write to half the shared pages. How many page copies result? Relate to `fork`+`exec` patterns in shells.

## 15. Further Reading

- Silberschatz, Galvin & Gagne, *Operating System Concepts*, chapters on memory management — the standard treatment of paging, replacement, and segmentation.
- Arpaci-Dusseau & Arpaci-Dusseau, *Operating Systems: Three Easy Pieces* (OSTEP), chapters on address spaces and the page table — the most accessible modern derivation of address translation.
- Linux kernel documentation: `Documentation/mm/` — authoritative on kswapd, LRU lists, THP, and MGLRU internals.
- Denning, "Working Sets Past and Present" (1968/1980) — the original working-set model.
- Megiddo & Modha, "ARC: A Self-Tuning, Low Overhead Replacement Cache" (USENIX FAST 2003) — the adaptive replacement algorithm that influenced modern caches.
- glibc manual, "Memory Allocation" chapter; `malloc(3)` man page — for arena/bin mechanics.
