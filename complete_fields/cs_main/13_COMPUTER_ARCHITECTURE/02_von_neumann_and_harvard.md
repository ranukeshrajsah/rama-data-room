---
id: "13-02"
title: "Von Neumann and Harvard Architectures: Memory Organization and Its Consequences"
domain: "Computer Architecture"
subdomain: "Computer Organization"
abstract: "A detailed treatment of the two canonical memory organizations — Von Neumann (unified instruction/data memory) and Harvard (separate instruction and data memories) — their historical origins, modern variants (Harvard-with-unified-view, VLIW DSPs, microcontroller Harvard cores), the implications for self-modifying code, cache coherence, and performance, and how the distinction maps onto architectural vs. physical organization."
keywords: ["Von Neumann", "Harvard architecture", "memory organization", "self-modifying code", "instruction fetch", "DSP", "microcontroller"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-12-01"
version: "0.7"
sources:
  - "John von Neumann, 'First Draft of a Report on the EDVAC' (1945)"
  - "Patterson & Hennessy, Computer Organization and Design"
  - "Tanenbaum, Structured Computer Organization"
evidence_class: "widely_accepted_practice"
related: ["13-01", "13-09", "13-10"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/13_COMPUTER_ARCHITECTURE/02_von_neumann_and_harvard.md
document_type: document
last_reviewed: 2026-12-01
---

# Von Neumann and Harvard Architectures

## 1. Historical Origins

The **stored-program computer** concept — instructions stored in memory
alongside data, fetched and executed sequentially — was developed
collaboratively in the mid-1940s by groups at the University of Pennsylvania
(Moore School, ENIAC/EDVAC), Princeton (von Neumann's Institute for Advanced
Study group), and Cambridge (EDSAC). Von Neumann's June 1945 *First Draft of
a Report on the EDVAC* described a stored-program machine with a central
control, arithmetic unit, and a single memory holding both instructions and
data. The report was widely circulated and popularized the design; EDSAC
(1949, Cambridge) was arguably the first practical stored-program computer to
run a regular service, while the Manchester "Baby" (1948) was the first to
run a stored program from electronic memory.

Important historiographical note: the architecture is "Von Neumann" by
convention, but the stored-program idea was not von Neumann's alone. The
EDVAC report was drafted by von Neumann from discussions with the ENIAC
designers (Mauchly, Eckert, Burks, Sharpless, and others). Modern scholarship
treats the architecture as a collaborative product of the 1940s stored-program
community, not a single inventor's creation.

## 2. The Von Neumann Model

A **Von Neumann machine** has:

- A **single address space** holding both instructions and data.
- A **sequential fetch-decode-execute cycle**: instructions are fetched from
  memory in address order (modulo branches), decoded, and executed one at a
  time.
- **Mutable memory**: the same memory cells can be read as data or written
  with new instructions.

Consequences:

- **Universality**: any computable function can be executed by loading the
  right program — the hardware is fixed, the software varies. This is the
  foundation of the general-purpose computer.
- **Self-modification**: a program can write to memory locations that will
  later be fetched as instructions. Historically used for efficiency
  (patching code) and in some early software; now largely prevented by
  memory-protection mechanisms (write-protected code pages, W^X —
  write-xor-execute policies).
- **Memory bottleneck**: instructions and data compete for the same memory
  bandwidth. The famous **von Neumann bottleneck** — the limited rate at
  which data can be transferred between CPU and memory relative to processor
  speed — remains a first-order performance constraint, addressed by caches,
  wider buses, and prefetching.
- **Coherence simplicity**: because instruction and data share one address
  space, a single cache-coherence protocol suffices; instruction fetches are
  just reads from the same memory.

Essentially all modern general-purpose CPUs (x86-64, Armv8/9, RISC-V) are
Von Neumann at the architectural level, even when their microarchitectures
use physically separate caches for instructions and data (I-cache vs.
D-cache). The single address space is what makes them Von Neumann — the I/D
split is an internal optimization invisible to software (except for
self-modifying-code handling, where the architecture must guarantee
coherence between I- and D-caches, e.g., via self-modifying-code snooping or
explicit invalidation).

## 3. The Harvard Model

A **Harvard machine** has:

- **Physically separate instruction and data memories** (or separate ports to
  a unified memory).
- **Simultaneous access**: instruction fetch and data access can occur in
  parallel — no bus contention between fetch and load/store.
- **Fixed program memory**: historically, program memory was ROM or otherwise
  non-writable, simplifying memory protection.

Consequences:

- **Bandwidth**: up to 2× memory bandwidth for workloads that fetch
  instructions and access data simultaneously (common in DSP inner loops).
- **Deterministic timing**: fixed-latency program memory (often ROM) gives
  predictable execution — valuable in real-time embedded systems.
- **No self-modifying code**: instruction memory is typically not writable.
- **Complexity**: two memories to manage; loading a new program requires a
  loader or reprogramming; program updates are harder.

Harvard organization is common in:

- **Microcontrollers**: many ARM Cortex-M cores, AVR (Atmel/Microchip), PIC
  (Microchip), and numerous RISC-V microcontroller cores implement Harvard
  organization — separate program flash and data RAM with independent buses.
  Some expose a unified memory map to software via bus bridges or by mapping
  program memory into the data address space (creating a "Harvard architecture
  with Von Neumann view").
- **DSPs**: Texas Instruments C6000, Analog Devices SHARC, and similar
  processors use Harvard or modified-Harvard organization with multiple memory
  banks to feed their VLIW pipelines.
- **FPGAs / soft cores**: Harvard organization is natural for soft-processor
  implementations where instruction and data memories are physically distinct
  BRAM blocks.

## 4. The Spectrum in Practice

Real systems rarely sit at the pure endpoints:

| Organization | Examples |
|---|---|
| Pure Von Neumann | Early PCs, most mainframes historically |
| Von Neumann with Harvard microarchitecture | Modern CPUs (separate I/D caches, unified address space) |
| Harvard with Von Neumann view | Many microcontrollers (separate program/data memories, unified or bridged address map) |
| Modified Harvard | DSPs (separate program/data memories with DMA access to both) |
| VLIW Harvard | TI C6000, some DSPs |

The key insight: **the programmer-visible memory model** (can I write to
instruction memory? is there one address space?) is an architectural property;
**physical memory organization** (are instruction and data in the same SRAM
array? same bus?) is an implementation detail. The two are related but
distinct.

## 5. Self-Modifying Code and Its Modern Fate

Self-modifying code (SMC) was common in early software for:

- **Efficiency**: patching instructions to specialize loops (e.g., replacing
  a multiply by shift when the multiplier becomes a power of two).
- **Obfuscation**: early copy protection and malware.
- **Dynamic code generation**: JIT compilers, threaded interpreters.

Modern systems handle SMC through:

- **W^X (write-xor-execute)**: memory pages are either writable or executable,
  never both. Prevents SMC entirely at the OS level.
- **Cache coherence for SMC**: on processors with separate I- and D-caches,
  self-modifying code requires the processor to snoop stores to instruction
  addresses and invalidate the corresponding I-cache lines. x86-64
  microarchitectures implement this; RISC-V requires software to execute a
  fence + instruction-cache invalidate sequence for SMC.
- **JIT compilation**: modern JITs (Java HotSpot, JavaScript engines, .NET)
  write generated code to specially-marked executable pages and manage
  coherence explicitly — they do not rely on SMC through normal data writes.

## 6. Performance Implications

- **Instruction fetch bandwidth**: Von Neumann machines must arbitrate memory
  bandwidth between instruction fetch and data access. Pipelining and
  superscalar execution increase fetch bandwidth demands; prefetching and
  large caches mitigate this.
- **Branch prediction**: Von Neumann machines fetch instructions sequentially;
  branch prediction is essential to keep the pipeline fed when branches
  redirect fetch. Harvard machines with fixed program memory don't fundamentally
  change branch behavior but can fetch ahead without data-access contention.
- **Memory latency hiding**: both models benefit from caches; Harvard systems
  with separate instruction and data caches can sustain higher effective
  bandwidth but face coherence challenges if program memory is writable.
- **Embedded systems**: Harvard organization in microcontrollers provides
  deterministic fetch (program memory is flash/ROM) and parallel data access,
  simplifying real-time timing analysis.

## 7. Architectural vs. Physical Organization

A subtle but important distinction:

- **Architectural organization**: the programmer-visible memory model —
  address spaces, whether instruction and data share an address space,
  memory-mapped I/O, cacheability attributes.
- **Physical organization**: how memory is actually built — SRAM arrays,
  DRAM banks, separate I/D caches, memory controllers, bus widths.

A CPU can be architecturally Von Neumann (single address space) but physically
Harvard (separate I- and D-caches, separate memory controllers for instruction
and data prefetch). Conversely, a Harvard-architecture microcontroller may
present a Von Neumann view to software by bridging program memory into the
data address space.

## 9. Worked Example: Classifying Real Instruction Streams

The Von Neumann vs. Harvard distinction is easiest to see by examining
what an actual program's memory traffic looks like. Take a compiled loop
on a hypothetical machine — the *shape* of the traffic is what matters,
not any specific product (examples below are generic/illustrative).

**Von Neumann stream (illustrative x86-64-like):**

```
Address    Content
0x400000   push rbp          <- instruction fetch
0x400001   mov rbp, rsp      <- instruction fetch (variable length!)
0x400003   mov [rbp-8], rdi  <- instruction fetch + DATA WRITE to stack
0x400007   call sub_401000   <- instruction fetch + return-address write
...        (stack now holds data interleaved with nothing — data lives
           in the SAME address space as code)
```

Key observation: the program counter walks through addresses that are
indistinguishable from data addresses. A stray write to 0x400003 can
corrupt the instruction stream — this is precisely why W^X (write-XOR-
execute) page permissions and CFI (control-flow integrity) exist on
modern systems (see 15-07). Self-modifying code, once a feature, is now
a security bug class (SMAP/SMEP mitigations on x86).

**Harvard stream (illustrative DSP-like):**

```
Program memory (P-bus)     Data memory (D-bus)
0x0000  MAC  acc, x, y     0x1000  x[0..N]   input samples
0x0001  MPY  t, x, y       0x2000  y[0..N]   coefficients
0x0002  ADD  acc, acc, t   0x3000  acc       accumulator state
0x0003  BNE  loop, cnt     0x3FFC  cnt       loop counter
```

The fetch unit only ever drives the P-bus; the datapath only drives the
D-bus. Two memory transactions can proceed *simultaneously* — a property
real DSPs (e.g., TI C6000-class VLIW DSPs, ADI SHARC, Cadence Tensilica
HX — all real product families) exploit for their multiply-accumulate
datapaths.

## 10. The Modified Harvard Spectrum

Real systems rarely sit at the pure endpoints:

- **Modified Harvard (cache level):** Instruction and data caches are
  physically separate (I-cache vs D-cache) but share the same main
  memory address space. Used by virtually every modern high-performance
  CPU — the separation exists because instruction fetches are
  read-only, prefetchable, and have different locality than data.
- **Modified Harvard (address space):** Some ISAs give instructions and
  data *separate address spaces* but allow explicit transfers between
  them — e.g., the classic Harvard DSPs where the program must issue a
  dedicated "load program memory" instruction to patch code.
- **Harvard with unified L2:** fetch and data streams share the last-
  level cache to reduce capacity duplication, while L1 stays split.

This spectrum matters for performance modeling: a split I/D cache
eliminates fetch-vs-data bank conflicts that plague unified caches,
but wastes capacity if a workload is data-heavy and instruction-light.

## 11. Timing Analysis: Why Harvard Helps DSPs

Consider a multiply-accumulate inner loop on a DSP:

- Von Neumann, single port: each iteration needs 2 instruction fetches
  (if 2-word instructions) + 3 data accesses (x, y, acc update) = 5
  memory transactions serialized on one port.
- Harvard, dual port: instruction fetches on P-port overlap data
  accesses on D-port → ~3 transactions' latency per iteration, and the
  D-port accesses can often be dual-issued (x and y in parallel if the
  data memory is dual-banked).

At a fixed memory clock, the Harvard organization can sustain roughly
2× the MAC throughput. This is the quantitative reason audio, radio
(SDR), and motor-control pipelines are built on Harvard DSPs rather than
general-purpose cores.

## 12. ISA-Level Consequences

Harvard ISAs often encode the memory space explicitly: an instruction
like `MOVL XAR0, *XAR1` in TI C6000 implicitly operates on data space;
program-space access requires the `P` register variant. This makes
pointer aliasing impossible by construction — a compiler can prove that
an instruction fetch can never be corrupted by a data store, simplifying
optimization.

Von Neumann ISAs instead rely on MMU page permissions (the U/S, R/W, X
bits in x86-64 page tables, ARM XPAC/UXN/PXN equivalents) to enforce the
same separation — enforcement is dynamic rather than architectural.

## 13. Exercises

1. Classify: (a) a microcontroller fetching opcodes from flash while
   reading sensor data from SRAM; (b) an x86-64 server running a VM;
   (c) a GPU fetching shader instructions while streaming vertex data.
   For each, state which caches/ports separate the streams.
2. A Harvard DSP has a 1-port program memory and a 2-port data memory
   running at 500 MHz. A VLIW instruction issues one MAC needing x, y,
   and acc. What is the minimum cycles/MAC, and how does dual-issue of
   independent x/y loads change it?
3. Explain why W^X enforcement is *necessary* on a Von Neumann machine
   but *free* on a Harvard machine, in terms of what the hardware can
   and cannot alias.
4. Sketch the page-table bits an x86-64 OS needs to mark a JIT-compiled
   code page: readable? writable? executable? Which combination is the
   classic transient-W^X violation (write while executable)?

## 14. The Turing Machine Connection

The von Neumann architecture is a physical implementation of a Turing
machine — the theoretical model of computation:

| Turing Machine | Von Neumann Machine |
|---|---|
| Tape (infinite memory) | RAM (finite but large) |
| Read/write head | Memory address bus |
| State register | Instruction register + PC |
| Transition table | Control unit (hardwired or microcoded) |

The Church-Turing thesis says any computable function can be computed by
a Turing machine — and thus by a von Neumann machine. This is why the
architecture is "universal" — it can compute anything computable.

**Practical limits:** real machines have finite memory, finite speed,
and finite precision — but for most practical purposes, they're
equivalent to Turing machines.

## 15. The Harvard Architecture's Niche

Harvard architecture (separate instruction and data memories) persists
in specific domains:

- **DSPs:** digital signal processors need simultaneous instruction
  fetch and data access — Harvard provides this without cache complexity.
- **Microcontrollers:** simple Harvard variants (e.g., AVR, PIC) use
  separate flash (program) and SRAM (data) — cheap, deterministic.
- **GPUs:** shader instruction fetch and vertex/texture data streams
  are separate — Harvard-like organization improves bandwidth.

**Modified Harvard:** modern CPUs use Harvard at the cache level (I-cache
vs. D-cache) but unified at main memory — getting Harvard's bandwidth
benefits without losing von Neumann's flexibility.

## 16. Exercises (continued)

9. Map Turing machine components to a real CPU: what's the "tape,"
   "head," "state," and "transition table"?
10. Why do DSPs use Harvard architecture? What performance benefit does
    simultaneous instruction/data access provide?
11. A microcontroller has 32KB flash (program) and 2KB SRAM (data).
    How does this differ from a von Neumann MCU with 34KB unified
    memory?
12. Modern CPUs use modified Harvard (separate I/D caches). Why is this
    better than pure Harvard or pure von Neumann?

## 17. Memory-Mapped I/O and the Address Space

A complete machine model must account for how devices are accessed.
Two classical approaches:

- **Port-mapped I/O (PMIO):** separate I/O address space, dedicated
  `in`/`out` instructions. x86 retains this for legacy devices.
- **Memory-mapped I/O (MMIO):** device registers appear in the physical
  address space — `mov eax, [0xFEC00000]` reads a device register.
  Used by virtually all modern systems (PCIe BARs, ARM device memory).

MMIO simplifies the ISA (no separate I/O instructions) but requires
the memory controller to route some addresses to devices rather than
DRAM — the **address decoder** must distinguish memory from I/O space.
On x86, the Memory Controller Hub (MCH) routes APIC, HPET, and PCI
decode ranges; on ARM, the bus fabric routes device regions.

## 18. Interrupts and Exceptions in the Machine Model

The control unit must handle asynchronous events:

- **Exceptions:** synchronous faults (bad address, div-by-zero),
  traps (breakpoints), aborts — caused by the instruction itself.
- **Interrupts:** asynchronous external events (timer, I/O completion,
  inter-processor interrupt) — not caused by the current instruction.

**Handling sequence (conceptual):**

1. Finish or squash current instruction (precise exception model).
2. Save state (PC, flags, registers) to stack or system registers.
3. Vector to handler address (IDT on x86, VBAR on ARM, mtvec on
   RISC-V).
4. Handler executes in privileged mode.
5. Return via `iret`/`eret`/`mret` restoring state.

The cost: pipeline flush + handler latency ≈ 20–100 cycles depending
on handler complexity. This is why interrupt moderation (batching,
coalescing) matters for high-rate devices like NVMe SSDs.

## 19. Exercises (continued)

13. A device register is at physical address 0xFEC00000. Write x86-64
    and AArch64 assembly to read it. What's the difference?
14. An interrupt fires every 1µs. Handler takes 500ns. What's the CPU
    overhead? How does interrupt moderation help?
15. Compare exception handling on x86 (IDT, ring change) vs. ARM
    (VBAR, EL change) vs. RISC-V (mtvec, privilege mode).
16. Design a minimal interrupt controller: 4 IRQ lines, priority
    encoding, mask register. Draw the block diagram.

## 17. Memory-Mapped I/O and the Address Space

A complete machine model must account for how devices are accessed.
Two classical approaches:

- **Port-mapped I/O (PMIO):** separate I/O address space, dedicated
  `in`/`out` instructions. x86 retains this for legacy devices.
- **Memory-mapped I/O (MMIO):** device registers appear in the physical
  address space — `mov eax, [0xFEC00000]` reads a device register.
  Used by virtually all modern systems (PCIe BARs, ARM device memory).

MMIO simplifies the ISA (no separate I/O instructions) but requires
the memory controller to route some addresses to devices rather than
DRAM — the **address decoder** must distinguish memory from I/O space.
On x86, the Memory Controller Hub (MCH) routes APIC, HPET, and PCI
decode ranges; on ARM, the bus fabric routes device regions.

## 18. Interrupts and Exceptions in the Machine Model

The control unit must handle asynchronous events:

- **Exceptions:** synchronous faults (bad address, div-by-zero),
  traps (breakpoints), aborts — caused by the instruction itself.
- **Interrupts:** asynchronous external events (timer, I/O completion,
  inter-processor interrupt) — not caused by the current instruction.

**Handling sequence (conceptual):**

1. Finish or squash current instruction (precise exception model).
2. Save state (PC, flags, registers) to stack or system registers.
3. Vector to handler address (IDT on x86, VBAR on ARM, mtvec on
   RISC-V).
4. Handler executes in privileged mode.
5. Return via `iret`/`eret`/`mret` restoring state.

The cost: pipeline flush + handler latency ≈ 20–100 cycles depending
on handler complexity. This is why interrupt moderation (batching,
coalescing) matters for high-rate devices like NVMe SSDs.

## 19. Exercises (continued)

13. A device register is at physical address 0xFEC00000. Write x86-64
    and AArch64 assembly to read it. What's the difference?
14. An interrupt fires every 1µs. Handler takes 500ns. What's the CPU
    overhead? How does interrupt moderation help?
15. Compare exception handling on x86 (IDT, ring change) vs. ARM
    (VBAR, EL change) vs. RISC-V (mtvec, privilege mode).
16. Design a minimal interrupt controller: 4 IRQ lines, priority
    encoding, mask register. Draw the block diagram.

## 19. Buses and Interconnect in the Machine Model

The classical von Neumann machine uses a shared bus connecting CPU,
memory, and I/O. Modern systems replaced the single bus with layered
interconnects:

- **On-chip:** Network-on-Chip (NoC) — packet-switched fabric between
  cores, caches, memory controllers. Replaces the front-side bus.
- **Socket-to-socket:** Intel UPI, AMD Infinity Fabric — coherent
  interconnect between CPU sockets.
- **Device attach:** PCIe — point-to-point serial links for GPUs,
  NVMe SSDs, NICs.
- **Memory:** DDR channels — point-to-point between memory controller
  and DRAM.

Each level has different latency, bandwidth, and coherence semantics —
the "bus" abstraction hides enormous complexity.

## 20. Exercises (continued)

17. A system has CPU + GPU + NVMe SSD + NIC. Draw the interconnect
    topology: which links are coherent, which are not?
18. Compare front-side bus (FSB, legacy) vs. integrated memory
    controller (IMC, modern): what's the bandwidth difference?
19. A NoC has 4×4 mesh topology. What's the worst-case hop count?
    How does this affect latency?
20. Research: pick a real system (e.g., AMD EPYC, Intel Xeon). Map its
    interconnect hierarchy: on-die NoC, socket links, PCIe root ports.

## 8. Summary

- **Von Neumann**: single address space, stored-program, universal, mutable
  code, cache-coherent I/D views required for SMC.
- **Harvard**: separate instruction/data memories, higher bandwidth,
  deterministic timing, no SMC, common in MCUs and DSPs.
- **Modern practice**: architectural Von Neumann is dominant; Harvard
  organization survives as a physical/microarchitectural optimization
  (separate I/D caches) and in embedded systems with modified Harvard
  organization.
- The distinction matters for correctness (SMC, coherence), performance
  (bandwidth, timing), and security (W^X, code protection).
