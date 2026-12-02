---
id: "13-03"
title: "Instruction Set Architectures: Encoding, Addressing Modes, and the ISA Contract"
domain: "Computer Architecture"
subdomain: "Instruction Set Architecture"
abstract: "A systematic treatment of instruction set architecture: instruction formats and encoding, operand types, addressing modes, data representations, control flow, exceptions, and the ISA as a contract between software and hardware. Covers CISC and RISC design philosophies at the ISA level (detailed RISC-vs-CISC comparison is in 13-04), and distinguishes architectural specification from implementation."
keywords: ["ISA", "instruction encoding", "addressing modes", "operands", "data representation", "exceptions", "RISC", "CISC"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-12-01"
version: "0.6"
sources:
  - "Hennessy & Patterson, Computer Architecture: A Quantitative Approach"
  - "RISC-V Unprivileged ISA Specification (riscv.org)"
  - "Intel 64 and IA-32 Architectures Software Developer Manuals"
  - "Arm Architecture Reference Manual (Armv8-A/Armv9-A)"
evidence_class: "officially_specified"
related: ["13-04", "13-06", "13-07"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/13_COMPUTER_ARCHITECTURE/03_instruction_set_architecture.md
document_type: document
last_reviewed: 2026-12-01
---

# Instruction Set Architectures

## 1. What an ISA Is

An **instruction set architecture (ISA)** is the complete specification of the
interface between software and hardware: the instructions a processor
executes, the registers it exposes, the data representations it supports, the
addressing modes it provides, and the exception/trap model that governs
errors and interrupts. The ISA is what makes a binary program portable across
implementations — two chips implementing the same ISA can run the same
compiled code.

The ISA is distinct from:

- **Microarchitecture**: how instructions are implemented internally
  (pipelining, superscalar, out-of-order). Two implementations of the same ISA
  can have radically different microarchitectures.
- **Organization**: the physical structure (bus widths, cache sizes). These
  affect performance but not correctness of ISA-level software.

The ISA is a **contract**: hardware must implement every architecturally
visible behavior correctly (instruction semantics, exception behavior,
memory ordering), while implementation details are free to vary.

## 2. Instruction Formats

Instructions are encoded as binary patterns. The general format divides an
instruction word into fields:

```
[ opcode | operands/registers | immediate | addressing mode | ... ]
```

Design choices:

- **Fixed-length vs. variable-length**: RISC ISAs (RISC-V, Armv8 in A64 state)
  use fixed 32-bit instructions; x86-64 uses variable-length instructions
  (1–15 bytes). Fixed length simplifies decode and enables dense
  implementations; variable length saves code size but complicates decode and
  prefetch.
- **Opcode space**: the opcode field identifies the operation. RISC-V uses a
  7-bit opcode field (with opcode maps/extensions for more operations);
  x86-64 uses 1–2 byte opcodes with prefixes.
- **Register fields**: fields specifying source/destination registers.
- **Immediate fields**: embedded constants.
- **Addressing mode fields**: how memory operands are computed.

A well-designed ISA balances encoding density, decode complexity, and
expressiveness. The RISC-V specification, for example, standardizes a 32-bit
base encoding with opcode maps for extensions (M, A, F, D, C for compressed
16-bit instructions, etc.), allowing implementers to include only needed
extensions.

## 3. Operand Types

ISAs define the data types instructions operate on:

- **Integer**: byte (8-bit), halfword (16-bit), word (32-bit), doubleword
  (64-bit), and in some ISAs quadword (128-bit) or wider (vector registers).
- **Floating-point**: IEEE 754 binary32 (single), binary64 (double),
  binary16 (half), and in extensions binary128, bfloat16, FP8.
- **Address**: pointers/addresses are typically the same width as the
  general-purpose registers (64-bit in x86-64 and Armv8 A64, 32-bit in RV32).
- **Vector/SIMD**: packed data types for parallel operations.

Data representation includes endianness (little-endian vs. big-endian),
alignment requirements, sign extension vs. zero extension, and conversion
between widths. These are ISA-level decisions affecting binary compatibility
and performance.

## 4. Addressing Modes

Addressing modes specify how memory operands are located:

- **Immediate**: the operand is embedded in the instruction.
- **Register**: the operand is in a register.
- **Direct**: the operand is at a fixed address embedded in the instruction.
- **Register indirect**: the operand is at the address in a register.
- **Base + offset**: the operand is at `[base register + immediate offset]` —
  the dominant mode in modern ISAs (RISC-V `ld rd, offset(rs1)`; Arm
  `[Xn, #imm]`).
- **Indexed/scaled**: `[base + index*scale]` for array access.
- **PC-relative**: address computed relative to the program counter — used
  for position-independent code and literal pools.
- **Pre/post-increment**: address register updated before/after access —
  common in DSPs and some embedded ISAs.

Modern ISAs tend to have simple addressing modes (base+offset, PC-relative)
with complexity pushed to the compiler; older CISC ISAs had many addressing
modes including memory-indirect and complex EA computation.

## 5. Control Flow

Control flow instructions alter the sequential execution order:

- **Branches**: conditional and unconditional jumps. Architectures differ in
  whether branches are PC-relative, absolute, or register-indirect; whether
  they have delay slots (architecturally visible — the instruction after a
  branch executes before the branch takes effect); and branch prediction hints.
- **Subroutine calls/returns**: `call`/`ret` or `bl`/`ret` (Arm), `call`/`ret`
  (x86). Involve stack manipulation (push return address, pop on return) or
  link registers (Arm `x30`).
- **Jump tables**: computed/indirect branches for switch statements.
- **Exceptions/traps**: synchronous (divide by zero, page fault, illegal
  instruction) and asynchronous (interrupts). The ISA specifies which
  exceptions exist, their priority, and how state is saved/restored.
- **System calls**: instructions that transfer control to the OS kernel
  (x86 `syscall`/`sysenter`, Arm `svc`, RISC-V `ecall`).

## 6. The ISA Contract: What Software Can Rely On

Software written to an ISA can rely on:

- **Instruction semantics**: the architecturally defined result of each
  instruction for all valid inputs, including edge cases (overflow, carry,
  denormals, NaN handling in floating point).
- **Register state**: the set of architecturally visible registers and their
  reset values.
- **Memory model**: the ordering guarantees for loads/stores, what
  constitutes a data race, fence/barrier instructions.
- **Exception behavior**: which conditions trap, what state is preserved,
  how handlers are invoked.
- **Privilege levels**: user vs. supervisor modes, which instructions are
  privileged, memory protection mechanisms.

The ISA does **not** guarantee:

- **Timing**: how many cycles an instruction takes, pipeline behavior,
  cache hit rates. These are microarchitectural and vary across
  implementations.
- **Physical resources**: number of execution units, cache sizes, bus widths.
- **Performance**: only correctness is guaranteed; performance is a separate
  contract (e.g., Arm's optional architecture features, RISC-V's "Zicntr"
  performance counters).

This separation enables **binary compatibility**: software compiled for an
ISA runs on any conforming implementation, though performance varies. It also
enables **implementation freedom**: a vendor can implement the same ISA with
a simple in-order pipeline or a complex out-of-order superscalar design.

## 7. Major ISA Families (Overview)

This treatise covers ISA concepts generically. Specific families are covered
in detail elsewhere:

- **x86-64** (Intel/AMD): CISC, variable-length instructions, 16 GP registers,
  complex addressing modes, strong backward compatibility dating to 8086.
  See 13-16 for implementation notes.
- **Armv8-A/Armv9-A**: RISC, 32-bit fixed-length A64 instructions, 31 GP
  registers, extensive extensions (NEON, SVE, SME), strong power efficiency.
  See 13-16.
- **RISC-V**: open RISC ISA, 32/64/128-bit variants, modular extensions,
  royalty-free, growing ecosystem. See 13-16.
- **Power ISA** (formerly PowerPC): RISC, used in IBM POWER servers and
  embedded.
- **MIPS**: historically important RISC, now largely in embedded/legacy.
- **SPARC**: RISC, Oracle/Sun lineage, declining.

## 8. ISA Extensions and Evolution

ISAs evolve via extensions that add instructions while preserving backward
compatibility:

- **RISC-V**: modular extension model — base ISA plus optional extensions
  (M=integer multiply/divide, A=atomics, F/D=single/double FP, C=compressed
  16-bit, V=vector, etc.). Implementers choose which extensions to include.
- **Arm**: architecture versions (Armv7, Armv8-A, Armv9-A) add mandatory and
  optional features; implementers license architecture versions.
- **x86-64**: vendor-specific extensions (Intel AVX, AMD equivalents, AES-NI,
  etc.) that are de-facto standards; the ISA is controlled by Intel/AMD
  compatibility requirements.

Extensions create a challenge: software must detect which extensions are
available (via CPUID on x86, ID registers on Arm/RISC-V) and dispatch
accordingly, or rely on the OS/hypervisor to enable them.

## 9. Encoding Examples (Conceptual)

To illustrate, consider a hypothetical RISC instruction format:

```
31      25 24    20 19    15 14    12 11      7 6       0
[ opcode 7b ] [ rs1 5b ] [ rs2 5b ] [ funct3 3b ] [ rd 5b ] [ opcode2 7b ]
```

This is illustrative of RISC-V-style encoding (actual RISC-V uses opcode
maps). The fields specify: operation, source register 1, source register 2,
function selector, destination register, and secondary opcode.

For x86-64, instructions are variable-length with prefixes (REX, operand-size,
address-size, segment, VEX/EVEX for SIMD), opcode bytes, ModRM/SIB bytes for
operand specification, and immediate/displacement fields. Decode is
significantly more complex than fixed-length RISC, a fact that shapes
microarchitectural choices (e.g., x86 decoders are larger and more complex
than RISC decoders, contributing to power/area differences).

## 11. Worked Example: Encoding the Same Add Three Ways

Take `r8 = r1 + r2` and encode it in three real instruction formats.
(All encodings below are illustrative reconstructions of public ISA
conventions, not verbatim opcode maps.)

**A. Fixed 32-bit RISC (ARM A64 / RISC-V RV32I style):**

```
31        25 24  20 19  15 14  12 11   7 6    0
|  opcode   | rd  | rs1  |funct3| rs2  |opcode2|
| 0110010   | 01000| 00001| 000  | 00010| 0110011 |
```

Fields are aligned to powers of two for cheap decode: opcode slices at
bit boundaries, register fields all 5 bits. Decode is a single level of
AND-OR logic — this is why RISC front ends can sustain wide fetch.

**B. Variable-length CISC (x86-64 style):**

```
REX.W (0100 1 000)  01 (ADD /r)  ModRM  SIB? disp? imm?
```

The same semantic operation becomes `48 01 D0` (3 bytes: `add rax, rdx`
in 64-bit mode) or `01 D0` in 32-bit mode. Length is discovered only by
walking prefixes → opcode → ModRM → SIB → displacement → immediate. This
is why x86 decode is the hardest part of the front end (see 13-04, 13-05).

**C. Stack machine (a hypothetical JVM bytecode style):**

```
iadd   ; pops two ints, pushes sum — no register fields at all
```

Encoding density is maximal (1 byte), but every operation needs stack
traffic; performance depends entirely on the microarchitecture's ability
to keep operands in a register-renamed stack cache (13-06).

## 12. Addressing Modes and Effective-Address Calculation

The ISA must define how operand addresses are formed. Common modes:

| Mode | Effective address | Example use |
|---|---|---|
| Immediate | operand is in the instruction | `addi r1, r2, 42` |
| Register direct | EA = reg | `mov r1, r2` |
| Register indirect | EA = [reg] | `ldr r1, [r2]` |
| Base + offset | EA = [reg + imm] | `ldr r1, [sp, #-16]` |
| Base + index × scale + disp | EA = [base + index*scale + disp] | x86 ModRM/SIB, ARM extended register |
| PC-relative | EA = PC + imm | `b .L1`, `adrp` |
| Absolute | EA = imm | rare today; needs relocation support |

**Microarchitectural cost:** each addressing mode is a different
combinational path in the AGU (address generation unit). Complex modes
(base+index*scale+disp) require a multiplier or shift-add tree in the
AGU — one reason x86's SIB addressing is more expensive than RISC-V's
simple `[rs1 + imm]` in loads/stores.

## 13. Control Flow and the Branch Problem

Every ISA needs branches; every branch threatens pipeline performance
(13-07). ISA-level choices that affect branch cost:

- **Branch delay slots** (MIPS I–IV, some SPARC): the instruction
  after the branch always executes; compilers must fill the slot or
  insert nops. Modern ISAs dropped this once dynamic prediction made
  static scheduling obsolete.
- **Conditional moves / predication** (ARM predicated execution, Itanium's
  explicit predication, CMOVcc on x86): convert short conditional
  branches into straight-line code. Wins when the branch is
  unpredictable and the distance short; loses when both sides are
  expensive.
- **Compare-and-branch fusion** (AArch64 `cmp`+`b.cond` pairing, RISC-V
  `beq` reads registers directly): saves a uop and a register read.
- **Link register vs. stack return address**: ARM's `bl`/`ret` via `x30`
  avoids a memory access per call — measurably faster for call-heavy
  workloads but complicates tail calls and exceptions (needs shadow
  stacks on modern cores, e.g., ARMv8.3 pointer-authentication and
  shadow-call-stack features).

## 14. Exception and Interrupt Models

The ISA must specify how control leaves the normal stream:

- **Synchronous exceptions**: faults (bad address, div-by-zero), traps
  (breakpoints), aborts. The CPU saves PC (+ cause) and vectors to a
  handler — a memory fetch itself, i.e., an asynchronous event that
  the front end must flush or squash.
- **Asynchronous interrupts**: external lines, timers, IPI (inter-
  processor interrupts in multicore). Usually masked per-priority;
  x86 has 256 IDT vectors, ARM GIC supports thousands of interrupt IDs.
- **System calls**: the deliberate trap from user to kernel mode
  (`syscall`/`svc`). The ISA defines which registers carry args and
  return values, and what state is sanitized — a huge part of the
  security boundary (15-07).

**Timing note:** every exception costs a pipeline flush on in-order
cores (all speculative work discarded) and a reorder-buffer squash on
OOO cores — the deeper the speculation (13-06), the more expensive the
flush, which is why interrupt moderation (batching, coalescing) is a
real system-design lever.

## 15. Exercises

1. Encode `sub x5, x6, x7` and `andi x5, x5, 0xFF` in RV32I; identify
   which field distinguishes them and how funct3/funct7 disambiguate.
2. An x86 `mov rax, [rbx + rcx*4 + 0x20]` needs ModRM + SIB + disp32 =
   at least 7 bytes after prefixes. Trace the decode steps and count
   muxes in a plausible decoder. Why does this make x86 decode ~3–5×
   more complex than a fixed 32-bit RISC decode?
3. A branch is taken 70% of the time, mispredict cost 15 cycles,
   predictor accuracy 95%. Compute CPI contribution of branches for a
   loop that is 20% branches. Compare against converting half the
   branches to predicated CMOV with a 3-cycle select penalty.
4. Design (on paper) an ISA encoding for a 16-register machine with
   3 operand formats: RR (reg,reg,reg), RI (reg,reg,imm12), and a
   memory RI (reg, base+imm). Choose field widths and justify density
   vs. decode simplicity.

## 16. Encoding Density and Instruction Length

Instruction length affects fetch bandwidth and decode complexity:

| ISA | Length | Density | Decode complexity |
|---|---|---|---|
| x86-64 | 1–15 bytes | High (~4–5 avg) | Very high (variable) |
| AArch64 | 4 bytes (fixed) | Medium | Low (fixed) |
| AArch64 + Thumb | 2 or 4 bytes | High | Medium |
| RISC-V | 4 bytes (or 2 compressed) | Medium–High | Low |
| MIPS | 4 bytes (fixed) | Medium | Low |
| 8051 | 1–3 bytes | Very high | Medium |

**Trade-off:** shorter instructions → better density (more fit in cache,
less fetch bandwidth) but more instructions for the same operation →
more decode work. Longer instructions → fewer instructions but more
fetch bandwidth per instruction.

**x86's variable length** gives best density (avg ~4–5 bytes) but
worst decode complexity — the frontend must handle prefixes, ModRM,
SIB, displacement, and immediate fields of variable length.

## 17. Operand Types and Addressing Modes

**Operand types:**
- **Immediate:** constant in instruction — fastest, no memory access.
- **Register:** value in register file — fast, no memory access.
- **Memory:** value in RAM — slow, but can address large data.

**Addressing modes** (how to compute memory address):

| Mode | Example | Effective address |
|---|---|---|
| Absolute | `mov eax, [0x1000]` | 0x1000 |
| Register indirect | `mov eax, [ebx]` | EBX |
| Base + offset | `mov eax, [ebx+8]` | EBX+8 |
| Base + index × scale | `mov eax, [ebx+ecx*4+8]` | EBX+ECX*4+8 |
| PC-relative | `jmp .L1` | PC + offset |

**Complex addressing** (base+index*scale+disp) is powerful but requires
an address generation unit (AGU) with multiplier — more hardware, more
delay. Simple addressing (register+offset) is cheaper but less flexible.

## 18. Exercises (continued)

13. Compare instruction density: x86 `add eax, [ebx+ecx*4+8]` (7 bytes,
    1 instruction) vs. RISC-V equivalent (4 instructions, 16 bytes).
    Which is more fetch-bandwidth-efficient?
14. Design an ISA with 3 addressing modes: immediate, register, and
    base+offset. How many bits for opcode+mode?
15. A program has 30% memory operands. On a machine with 1 load/store
    port, what's the bottleneck? How does addressing mode complexity
    affect this?
16. Research: pick a real ISA (e.g., ARM Thumb-2, RISC-V C extension).
    How does it achieve density without full variable-length
    complexity?

## 19. Instruction Encoding: Real Examples

**RISC-V RV64I `add x5, x6, x7`:**

```
31      25 24  20 19  15 14  12 11   7 6    0
| 0000000 | 00111 | 00110 | 000 | 00101 | 0110011 |
 opcode=0110011, funct3=000 (ADD), rd=5, rs1=6, rs2=7
```

**ARM A64 `add x5, x6, x7`:**

```
31        24 23  22 21  16 15  10 9    5 4    0
| sf=1 op=0 S=0 | 01011 | shift=00 | Rm=7 | imm6=0 | Rn=6 | Rd=5 |
```

**x86-64 `add rax, rbx`:**

```
48 01 D8  (REX.W + 01 /r + ModRM)
ModRM: 11 011 000 → mod=11 (reg-direct), reg=011 (rbx), rm=000 (rax)
```

## 20. Exercises (continued)

21. Decode `0x97B682B3` as RV64I — what's the instruction?
22. Compare encoding density: x86 `add rax, [rbx+rcx*4+8]` (7 bytes)
    vs. ARM `ldr x0, [x1, x2, lsl #2]` + `add` (8 bytes). Which is
    more compact?
23. RISC-V C extension: how does it encode `c.addi` in 16 bits?
    What's the format?
24. A JIT compiler targets x86-64 and RV64. What ISA features make
    deoptimization easier on one vs. the other?

## 21. RISC-V's Modular Extension System

RISC-V's key innovation: a minimal base ISA (RV32I/RV64I) plus
optional extensions that implementers can choose:

- **M:** integer multiply/divide.
- **A:** atomic operations (AMOs).
- **F/D:** single/double floating point.
- **C:** compressed 16-bit instructions (density).
- **V:** vector SIMD.
- **B:** bit manipulation (Zba, Zbb, Zbc, Zbs).
- **Custom:** vendor-specific extensions (XuanTie, SiFive custom).

This modularity lets a microcontroller implement only RV32I+C (tiny),
while a server implements RV64GC+V+custom — same base ISA, different
capabilities. The challenge: software must detect which extensions are
present (`HWCAP` in Linux) and dispatch accordingly.

## 22. Exercises (continued)

25. RISC-V C extension: how does it encode `c.addi` in 16 bits? What's
    the format? How does it achieve density?
26. A JIT compiler targets x86-64 and RV64. What ISA features make
    deoptimization easier on one vs. the other?
27. Compare encoding density: x86 `add rax, [rbx+rcx*4+8]` (7 bytes)
    vs. ARM `ldr x0, [x1, x2, lsl #2]` + `add` (8 bytes). Which is
    more compact?
28. Decode `0x97B682B3` as RV64I — what's the instruction?

## 23. System Calls and Privileged Instructions

The ISA must define how user code requests privileged services:

- **System call instruction:** `syscall` (x86-64), `svc #0` (ARM),
  `ecall` (RISC-V) — traps to kernel mode, saving user PC and
  sanitizing registers.
- **Privileged instructions:** `in`/`out` (x86 I/O ports), `msr`/`rdmsr`
  (model-specific registers), `hlt`, `cli`/`sti` — only executable in
  ring 0/EL1/S-mode; executing in user mode faults.
- **Memory protection:** page tables mark user pages U/S — kernel
  pages inaccessible from user mode (except via syscall).

**Calling convention:** registers carry args and return values —
x86-64 uses RDI, RSI, RDX, RCX, R8, R9; ARM uses X0–X7; RISC-V uses
a0–a7. The syscall number goes in a specific register (RAX on x86,
X8 on ARM, A7 on RISC-V).

## 24. Exercises (continued)

29. Write a system call wrapper in assembly for x86-64: set up args,
    execute `syscall`, check return value in RAX.
30. Compare syscall overhead: x86 `syscall` (~100ns) vs. ARM `svc`
    (~50ns) vs. RISC-V `ecall` (~50ns). Why the difference?
31. A user program tries to execute `in eax, dx` (I/O port read). What
    happens? How does the OS handle it?
32. Design a syscall ABI: which registers carry args, return values,
    syscall number? How many args can you support?

## 10. Summary

- An ISA is the software-hardware contract: instructions, registers, data
  types, addressing modes, exceptions, privilege.
- Instruction encoding balances density, decode complexity, expressiveness.
- Addressing modes evolved from many CISC modes to simple RISC modes
  (base+offset, PC-relative).
- The ISA guarantees correctness, not performance or timing.
- Extensions evolve ISAs while preserving compatibility.
- Major families: x86-64, Armv8/9, RISC-V, Power, MIPS, SPARC.
