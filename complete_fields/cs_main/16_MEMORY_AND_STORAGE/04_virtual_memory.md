---
id: memstor-004
title: Virtual Memory
domain: memory_and_storage
subdomain: virtual_memory
abstract: The virtual memory subsystem — address spaces, page tables, translation, the TLB, demand paging, page replacement, and the OS mechanisms that provide each process with a private, protected, demand-paged view of memory.
keywords: [virtual memory, page table, TLB, demand paging, page fault, page replacement, address space, swap, huge pages]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources: ["Silberschatz, Galvin & Gagne, Operating System Concepts", "Intel SDM Vol. 3A, Memory Management", "Linux kernel documentation, mm/"]
evidence_class: widely_accepted_practice
related: ["memstor-005", "memstor-006", "memstor-012", "memstor-013"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/16_MEMORY_AND_STORAGE/04_virtual_memory.md
document_type: document
last_reviewed: 2026-11-24
---

# Virtual Memory

## 1. Introduction

Virtual memory is the abstraction that makes modern computing possible: it presents each process with a private, contiguous, demand-paged address space, decouples the addresses a program uses from the physical memory backing them, and provides the foundation for memory protection, sharing, and oversubscription. Every mainstream operating system — Windows, Linux, macOS, *BSD, Android, iOS — implements a form of virtual memory, and the hardware support for it (page tables, TLBs, fault handling) is a defining feature of modern processors.

This treatise covers the concept and its hardware mechanisms: how address spaces are constructed, how translation works, how the TLB accelerates it, how demand paging brings pages in on first touch, how the OS manages the page table hierarchy and physical memory, and how modern extensions (huge pages, ASLR, KPTI) reshape the design. It is closely related to the treatises on address translation/protection and paging/segmentation in this directory.

## 2. Address Spaces

### 2.1 The virtual address space

Each process (or address space) is assigned a range of *virtual addresses* — typically 48-bit on x86-64 (256 TB), 52-bit with 5-level paging, 39-bit on ARMv8, and varying on other architectures. The address space is divided into regions for code, data, heap, stack, libraries, and mmap'd files. The OS maintains a *page table* that maps each virtual page (typically 4 KB) to a physical page frame or marks it as invalid/not-present.

The virtual address space is sparse: a process may use only a few hundred MB of a 256 TB space. This sparsity is handled naturally by multi-level page tables that allocate intermediate levels only where needed.

### 2.2 User/kernel split

The address space is divided into user-accessible and kernel-only regions. On x86-64, the low canonical half (0x0000...–0x7FFF...) is user space; the high half (0xFFFF8000...–0xFFFFFFFF...) is kernel space. On ARMv8, the split is configurable (e.g., 39/39 or 48/16). The boundary is enforced by the page table's user/supervisor (U/S) bits and by hardware mechanisms that prevent user code from accessing kernel mappings.

### 2.3 Per-process isolation

Because each process has its own page tables and its own virtual address space, processes cannot access each other's memory (unless explicitly shared via mmap or shared memory). This isolation is the foundation of security and stability: a buggy or malicious program can only corrupt its own address space.

## 3. Page Tables and Translation

### 3.1 Page table structure

A virtual address is divided into fields that index successive levels of the page table. For x86-64 4-level paging with 4 KB pages:

- Bits 47:39 → PML4 index (top level)
- Bits 38:30 → PDPT index
- Bits 29:21 → PD index
- Bits 20:12 → PT index
- Bits 11:0 → page offset (12 bits)

Each level is a table of 512 entries (9 bits), each entry 8 bytes, so each level is 4 KB. The full table hierarchy for one address space occupies up to 512 GB of page table space (512 × 512 × 512 × 8 bytes × 4 levels), but only the levels actually needed are allocated.

Each page table entry (PTE) contains: the physical page frame number (PFN) or next-level table address, flags (present, read/write, user/supervisor, accessed, dirty, global, NX), and on some architectures, protection keys or memory-type attributes.

### 3.2 The translation process

Translation walks the page table hierarchy: the MMU reads the PML4 entry for the top bits, then the PDPT entry, then the PD entry, then the PT entry, until it reaches a leaf PTE that maps to a physical page. Each level requires a memory access — up to 4 accesses for 4-level paging, 5 for 5-level. This would be catastrophically slow without the TLB.

### 3.3 The Translation Lookaside Buffer (TLB)

The TLB caches recent virtual→physical translations, typically 64–1536 entries, organized as fully associative or set-associative. A TLB hit resolves translation in 1 cycle; a TLB miss requires a page table walk (4–5 memory accesses) unless the walk is accelerated by a *page walk cache* (which caches intermediate-level entries) or hardware walkers.

TLB misses are expensive: a walk can take 20–100+ cycles. Modern CPUs use multi-level TLBs (L1 TLB ~64 entries, L2 TLB ~1536 entries, STLB ~shared), and some use *split TLBs* for instructions and data. The TLB's effective capacity determines how many pages can be accessed without walks — with 4 KB pages and 1536-entry L2 TLB, only ~6 MB of distinct pages can be cached, which is why *huge pages* (2 MB or 1 GB) are critical: they cover 512× or 262144× more memory per TLB entry.

### 3.4 Page faults and demand paging

When a PTE is not present (the page hasn't been loaded), the hardware raises a page fault. The OS handles the fault:

1. **Minor fault**: the page is in the page cache or swap; the OS maps it and retries.
2. **Major fault**: the page must be read from disk (or a file-backed mapping); the OS schedules I/O and blocks the process.
3. **Invalid access**: the page is not mapped (segfault); the OS kills the process or delivers SIGSEGV.

Demand paging means pages are loaded only when first touched — a program can have a large virtual footprint but only a small physical footprint. This is essential for running programs larger than physical memory and for efficient memory utilization.

## 4. Page Replacement and Memory Management

### 4.1 Physical memory management

The OS maintains a *free list* of physical page frames and allocates them on demand. When memory is exhausted, the OS must *reclaim* pages — evicting clean pages (simply dropping them, since they can be re-read from the backing file/swap) or dirty pages (writing them to swap first). The choice of which pages to evict is the *page replacement* problem.

### 4.2 Replacement algorithms

**LRU** is the classic: evict the least-recently-used page. It requires tracking access order — expensive in hardware but feasible in software with timestamp counters or approximation.

**Clock/second-chance** approximates LRU with a circular list and reference bits. Each page has a reference bit set on access; the clock hand clears bits and evicts the first page with a cleared bit. This is O(1) per eviction and widely used.

**FIFO** evicts the oldest page regardless of use. Simple but can evict hot pages.

**Working-set** models track the set of pages a process actively uses and evict pages outside the working set.

**Modern OS policies**: Linux uses a variant of the clock algorithm with *active/inactive* lists and *swappiness* parameter. The kernel also uses *reclaim* with *kswapd* daemon, *OOM killer* for extreme pressure, and *memory cgroups* for containerized workloads. Windows uses a similar standby/modified page list approach.

### 4.3 Swap and backing store

When physical memory is exhausted, dirty anonymous pages are written to *swap* (a dedicated partition or file) so they can be evicted. On access, they're read back (a major fault). Swap is slow (disk I/O) and should be minimized; modern systems often use *swap files* on SSDs or *zswap* (compressed swap in RAM) to reduce I/O. macOS uses *compressed memory* to avoid swap for moderately pressured systems.

## 5. Modern Extensions

### 5.1 Huge pages

Standard 4 KB pages cause TLB thrashing for large working sets. *Huge pages* (2 MB on x86-64, 1 GB on some architectures) cover 512× or more memory per TLB entry, dramatically reducing TLB misses. Linux supports *transparent huge pages* (THP) — the kernel automatically promotes aligned 2 MB regions when possible — and *hugetlbfs* for explicit huge page management. Huge pages also reduce page table memory overhead.

### 5.2 Address Space Layout Randomization (ASLR)

ASLR randomizes the base addresses of the stack, heap, libraries, and mmap regions, making it harder for attackers to predict addresses for exploitation. It's a security feature that slightly complicates debugging but has negligible performance impact.

### 5.3 Kernel Page Table Isolation (KPTI)

Meltdown/Spectre vulnerabilities (2018) revealed that speculative execution could leak kernel memory. KPTI (formerly KAISER) separates user and kernel page tables so the kernel's mappings aren't present in the user page table — at the cost of a TLB flush on every syscall/interrupt (the "KPTI tax" of ~5–30% on syscall-heavy workloads). Modern CPUs with *PCID* (Process-Context Identifiers) mitigate this by tagging TLB entries per process, avoiding full flushes.

### 5.4 Memory protection keys and domains

x86 PKU (Protection Keys for Userspace) and ARM MTE (Memory Tagging Extension) add per-page access permissions beyond U/S — enabling fine-grained protection within the user address space (e.g., protecting cryptographic keys from buffer overflows). These are used by hardened allocators and language runtimes.

## 6. Performance Considerations

### 6.1 TLB miss costs

TLB misses are expensive: a page walk takes 4–5 memory accesses (~200–500 cycles for DRAM). For workloads with large working sets (databases, scientific computing), TLB misses can dominate. Mitigations: huge pages, prefetching page table entries, software-managed TLB (e.g., Java's `-XX:+UseLargePages`), and NUMA-aware page placement.

### 6.2 Page fault handling

Page faults are handled in software and can be costly: a major fault involves disk I/O (milliseconds). Applications can reduce faults by touching pages proactively (prefaulting), using `mlock`/`VirtualLock` to pin critical pages, or using huge pages to reduce fault frequency.

### 6.3 NUMA and page placement

In multi-socket systems, memory is attached to specific sockets. Accessing remote memory (NUMA node) is slower (~1.5–2× latency). The OS's *first-touch* policy places pages on the node of the thread that first accesses them; explicit `mbind`/`set_mempolicy` can control placement. NUMA-aware scheduling keeps threads on the node owning their memory.

## 7. Operating System Implementations

### 7.1 Linux

Linux uses a 4-level (or 5-level with `CONFIG_X86_5LEVEL`) page table, demand paging, and a sophisticated reclaim system. Key features: transparent huge pages, KSM (kernel samepage merging), userfaultfd (userspace page fault handling), memory cgroups, NUMA balancing, and `mmap`-based shared memory.

### 7.2 Windows

Windows uses a similar demand-paged virtual memory system with a standby/modified page list, working-set trimming, and support for large pages. It integrates with the cache manager for file-backed pages and uses `VirtualAlloc`/`MapViewOfFile` for memory mapping.

### 7.3 macOS/XNU

XNU uses a Mach-based VM system with demand paging, copy-on-write for fork, and compressed memory. It integrates with the unified buffer cache and uses `vm_map` for address space management.

## 8. A Page Fault, End to End: The Linux Path

It is worth tracing a single page fault through the kernel to see where the hierarchy of abstractions bottoms out. A userspace process executes a load to a not-present page:

1. **CPU trap.** The MMU raises a page fault; the CPU vectors through the IDT to the kernel's page-fault handler (`exc_page_fault` on x86). The faulting address and error code (present/user/write bits) are pushed on the stack.

2. **MM struct lookup.** The kernel reads `current->mm`, finds the VMA (virtual memory area) covering the address via the mm's maple tree or red-black tree of VMAs. If no VMA covers the address, the fault is a segmentation violation — SIGSEGV to userspace.

3. **Permission check.** The VMA's flags (`VM_READ`, `VM_WRITE`, `VM_EXEC`) are checked against the fault type. A write to a read-only VMA without `VM_MAYWRITE` is a protection fault.

4. **Demand allocation.** For an anonymous private mapping, the kernel allocates a zero page (or a copy-on-write shared zero page for reads). For a file-backed mapping, it locates or reads the page from the backing file via the page cache. For swap, it schedules a swap-in.

5. **PTE population.** The kernel fills in the page table entry with the physical frame and permission bits, flushes the relevant TLB entries (or relies on the PCID/ASID mechanism to avoid a full flush), and returns to userspace.

6. **Retry.** The faulting instruction re-executes; this time the TLB hit or page-table walk finds a valid PTE and the access completes.

The expensive steps are 4 (disk I/O for cold pages) and 6's implicit TLB refill. Linux mitigates 4 with readahead — when a fault occurs, the kernel reads neighboring pages into the page cache so subsequent faults hit memory instead of disk. It mitigates 6 with huge pages and PCIDs. The whole design is a bet that faults are rare and clustered: once the working set is resident, the steady-state cost is just the TLB hit path.

## 9. Memory Layout of a Process: A Concrete Example

On x86-64 Linux with ASLR enabled, a typical process's virtual address space looks approximately like this (addresses randomized per-exec):

```
0x7fff_ffff_f000  ─┐  kernel space (shared, not user-accessible)
                   │  vsyscall / vDSO / stack guard
0x7fff_0000_0000  ─┤  stack (top, grows down)
                   │  ... mmap region (libraries, thread stacks) ...
0x7f00_0000_0000  ─┤
                   │  heap (brk, grows up) / mmap'd allocations
                   │  ... executable BSS ...
                   │  ... executable data ...
                   │  ... executable text ...
0x0000_5555_0000  ─┤  PIE base (randomized)
                   │
0x0000_0000_0000  ─┘  (null page, never mapped)
```

Each contiguous region is a separate VMA with its own permissions: text is `r-x`, data is `rw-`, stack is `rw-` with a guard page below, libraries are `r-x`/`rw-` per segment. The `cat /proc/self/maps` output is the userspace-visible version of this layout. The kernel's `vm_area_struct` for each region records permissions, backing file, and flags; `mmap`/`munmap` create and destroy VMAs, and the page tables are populated lazily on first touch — so `mmap` of a 1 TB file is nearly free until pages are actually accessed.

### 9.1 Overcommit, the OOM Killer, and memory pressure

Linux by default permits overcommit: `mmap` and `malloc` can reserve far more virtual memory than physical RAM plus swap, because pages are only allocated on fault. The OOM killer is the safety valve — when allocation fails system-wide, the kernel picks a process (scored by `oom_score`, roughly proportional to memory usage adjusted by `oom_score_adj`) and kills it. This design means a program can `mmap` terabytes of virtual address space while touching only megabytes; it also means memory exhaustion can be sudden and violent. `vm.overcommit_memory` (0 heuristic, 1 always, 2 strict ratio) and `vm.overcommit_ratio` let administrators tune the policy. The cgroup `memory.max` limit provides per-container enforcement, and the kernel's LRU-based reclaim (kswapd direct reclaim) tries to free page-cache and swap pages before invoking the OOM killer — the difference between "slow" and "killed" under memory pressure.

### 9.2 Shared memory and file mapping

`mmap` with `MAP_SHARED` on a file creates a shared mapping: writes go to the page cache and eventually the file, and other processes mapping the same file see the same physical pages — this is how databases like PostgreSQL share buffer pools across backends without copying. `MAP_PRIVATE` gives copy-on-write semantics: reads share the file's page-cache pages, writes trigger a private copy. `shmget`/`shmat` (System V) and `memfd_create` + `mmap` provide anonymous shared memory; `memfd` is the modern mechanism behind things like Wayland buffers and some container runtimes' shared memory.

## 10. Exercises

1. **Page-table walk simulation.** Implement a 4-level x86-64 page-table walker in Python: given a 48-bit virtual address and a physical memory array, extract the PML4/PDPT/PD/PT indices, follow the entries, and return the physical address. Add a TLB cache and count hits/misses on a synthetic access stream.

2. **Demand-paging trace.** Write a program that allocates 256 MB with `malloc` but touches only one page per 4 KB. Use `/proc/<pid>/status` (`VmRSS` vs `VmSize`) and `mincore()` to demonstrate that untouched pages are never faulted in.

3. **THP and TLB pressure.** Compare `perf stat -e dTLB-load-misses` for a 512 MB sequential scan with THP `always` vs `never`. Compute the expected TLB miss reduction from the page-size ratio.

4. **COW demonstration.** Fork a process that has 100 MB allocated, then modify one byte in the child. Use `smaps` to show that the child's RSS stays near zero-growth because pages are shared until written. Explain why this makes `fork` cheap for copy-on-write workloads like shell commands.

5. **ASLR entropy.** Run a PIE binary 1000 times and record its load address from `/proc/self/maps`. Estimate the entropy of the randomization (bits of variability) and discuss whether it is sufficient against a determined attacker with an info leak.

6. **OOM behavior.** In a VM with a memory cgroup limit, allocate memory until the cgroup's `memory.events` shows `oom_kill` increments. Compare the outcome with `vm.overcommit_memory=2` and a strict ratio: which fails faster, and which gives the process a chance to handle `ENOMEM`? Relate this to why databases prefer `MAP_NORESERVE` or explicit `mlock` for critical structures.

7. **Page-cache accounting.** Use `vmtouch -v` on a large file, then read it sequentially and observe `Cached` in `/proc/meminfo` grow. Evict with `POSIX_FADV_DONTNEED` and confirm `Cached` drops while `Unevictable`/`Mlocked` behave differently.

8. **Fault-path timing.** Use `perf probe` or `bpftrace` to trace `handle_mm_fault` entry/exit on a demand-paged workload. Break down the time into VMA lookup, allocation, and PTE install, and identify which stage dominates for anonymous vs. file-backed faults.

9. **Reading the map.** Run `cat /proc/self/maps` on a process that has `dlopen`ed a library and `mmap`ed a file. Identify the text/data/BSS regions of the executable, the shared library mappings, the heap, and the stack. Predict which regions are demand-paged and which are populated at exec time, then verify with `mincore()`. Discuss why the kernel can lazily populate even file-backed mappings, and what happens on first write to a `MAP_PRIVATE` file page.

## 11. Conclusion

Virtual memory is the foundation of modern computing: it provides isolation, protection, sharing, and oversubscription while hiding the complexity of physical memory management. Its hardware support (page tables, TLBs, fault handling) and software policies (replacement, NUMA, huge pages) are critical to performance and security. Understanding virtual memory is essential for systems programming, performance tuning, and security analysis, and the treatises that follow examine its components in detail.
