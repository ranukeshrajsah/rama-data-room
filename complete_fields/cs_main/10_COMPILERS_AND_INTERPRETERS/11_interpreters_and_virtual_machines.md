---
id: comp-interpreters-vms
title: "Interpreters and Virtual Machines: Execution Models, Bytecode, and Runtime Environments"
domain: compilers_and_interpreters
subdomain: runtime
target_field: 10_COMPILERS_AND_INTERPRETERS
abstract: "Treatise on interpreters and virtual machines: tree-walking vs. bytecode interpreters, VM architecture (stack vs. register), bytecode design, dispatch mechanisms, and the role of VMs in portability, safety, and performance. Surveys CPython, JVM, V8, BEAM, and WASM VMs."
keywords: [interpreter, virtual-machine, bytecode, stack-machine, register-machine, dispatch, cpython, jvm, v8, beam]
agent: agent_langs_compilers
verification_status: primary_sources_reviewed
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Aho, Lam, Sethi, Ullman — Compilers: Principles, Techniques, and Tools"
  - "JVM Specification"
  - "V8 documentation"
evidence_class: officially_specified
related: [comp-jit-compilation, comp-bytecode-systems, pl-runtime-systems]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/10_COMPILERS_AND_INTERPRETERS/11_interpreters_and_virtual_machines.md
document_type: document
last_reviewed: 2026-11-25
---

# Interpreters and Virtual Machines: Execution Models, Bytecode, and Runtime Environments

## 1. What is an interpreter?

An **interpreter** executes source code directly, without compiling to native code. Interpreters range from simple tree-walkers to sophisticated bytecode VMs with JIT.

## 2. Tree-walking interpreters

**Tree-walking interpreters** execute AST nodes directly:

```python
def eval(node):
    if node.type == 'binary_op':
        left = eval(node.left)
        right = eval(node.right)
        return apply_op(node.op, left, right)
    elif node.type == 'identifier':
        return lookup(node.name)
    # ...
```

**Pros**: simple, easy to debug, supports dynamic features.
**Cons**: slow, hard to optimize.

## 3. Bytecode interpreters

**Bytecode** is a low-level instruction set designed for interpretation. The compiler translates source to bytecode; a VM executes it.

### Stack-based VMs

**Stack machines** push operands onto a stack and operate on them:

```
load a      ; push a
load b      ; push b
add         ; pop b, pop a, push a+b
store x     ; pop into x
```

**Examples**: JVM, .NET CLR, WASM.

**Pros**: simple bytecode, portable, easy to verify.
**Cons**: stack overhead, harder to optimize.

### Register-based VMs

**Register machines** use virtual registers instead of a stack:

```
load r0, a
load r1, b
add r0, r0, r1
store x, r0
```

**Examples**: Lua, WebAssembly (some VMs), Dalvik (Android).

**Pros**: faster, easier to map to native registers.
**Cons**: more complex bytecode, larger instructions.

## 4. VM architecture

A typical VM has:

- **Bytecode interpreter**: dispatch loop executing bytecode.
- **Value representation**: how values are stored (tagged pointers, NaN boxing).
- **Memory management**: GC or reference counting.
- **Runtime services**: I/O, threading, reflection.

### Dispatch mechanisms

- **Switch-based**: `switch (opcode) { case ADD: ... }` — simple but slow.
- **Computed goto**: `goto *dispatch_table[opcode]` — faster on some architectures.
- **Tail-call threading**: each handler ends with a tail call to next handler — fastest.
- **Superinstructions**: combine common instruction sequences — reduces dispatch overhead.

## 5. Notable VMs

### JVM (Java Virtual Machine)

- **Stack-based**: operands on stack.
- **Typed**: bytecode includes type information.
- **Verified**: bytecode verifier ensures safety.
- **Multi-language**: Java, Scala, Kotlin, Clojure, Groovy.
- **JIT**: HotSpot (C1/C2), Graal.

### V8 (JavaScript)

- **Ignition**: bytecode interpreter.
- **TurboFan**: optimizing JIT.
- **Sparkplug**: baseline JIT.
- **Maglev**: mid-tier JIT.
- **Single-threaded**: event loop for concurrency.

### CPython

- **Bytecode interpreter**: stack-based.
- **Reference counting**: GC with cycle detection.
- **GIL**: global interpreter lock limits parallelism.
- **C extensions**: can call C functions directly.

### BEAM (Erlang VM)

- **Lightweight processes**: millions of processes per VM.
- **Message passing**: actors communicate via messages.
- **Distribution**: transparent process distribution.
- **Fault tolerance**: supervision trees.

### WASM (WebAssembly VM)

- **Sandboxed**: no direct memory access, linear memory.
- **Portable**: runs on any platform.
- **Fast**: near-native performance.
- **Interop**: can call JavaScript and vice versa.

## 6. Performance considerations

- **Dispatch overhead**: each bytecode instruction requires dispatch.
- **Memory access**: stack vs. register affects cache locality.
- **JIT compilation**: trade-off between startup and peak performance.
- **Value representation**: tagged pointers vs. NaN boxing affects performance.

## 7a. VM dispatch mechanisms in depth

The interpreter's inner loop is the performance-critical path. Different dispatch strategies:

### Switch-based dispatch

```c
while (1) {
    opcode = *pc++;
    switch (opcode) {
        case OP_ADD: /* ... */ break;
        case OP_LOAD: /* ... */ break;
        // ...
    }
}
```

**Pros**: simple, portable, easy to debug.
**Cons**: branch prediction suffers (indirect branch), ~10-20% overhead.

### Computed goto

```c
static void *dispatch_table[] = {
    &&op_add, &&op_load, // ...
};
while (1) {
    opcode = *pc++;
    goto *dispatch_table[opcode];
op_add: /* ... */ goto *dispatch_table[*pc++];
op_load: /* ... */ goto *dispatch_table[*pc++];
}
```

**Pros**: faster on some architectures (GCC extension).
**Cons**: non-portable, harder to debug.

### Tail-call threading

Each handler ends with a tail call to the next handler:

```c
int op_add(VM *vm) {
    // ... execute add ...
    return dispatch(vm); // tail call
}
```

**Pros**: fastest, no loop overhead.
**Cons**: requires careful stack management, compiler support.

### Superinstructions

Combine common instruction sequences:

```
LOAD_CONST + ADD  →  LOAD_ADD_CONST
LOAD_LOCAL + STORE_LOCAL → MOVE
```

Reduces dispatch overhead, improves cache locality.

## 7b. Value representation in depth

### Tagged pointers

Low bit distinguishes pointer from immediate:

```
0xxxxxxx  → Smi (small integer, shifted left 1)
1xxxxxxx  → pointer to heap object
```

**Pros**: fast, simple, no allocation for small integers.
**Cons**: limited to 31/63-bit integers, alignment requirements.

### NaN boxing

Use unused NaN bit patterns to represent doubles, integers, pointers:

```
0x7FF8... → double
0x7FF9... → pointer
0x7FFA... → integer
```

**Pros**: compact, no tagging overhead.
**Cons**: complex, architecture-specific, debugging difficult.

### Boxed values

Heap-allocate everything with type tags:

```c
struct Value {
    Type type;
    union {
        int i;
        double d;
        void *ptr;
    } data;
};
```

**Pros**: simple, flexible.
**Cons**: allocation overhead, cache misses, GC pressure.

## 7c. Memory management in VMs

- **Garbage collection**: automatic reclamation (most VMs).
- **Reference counting**: immediate reclamation, cycle detection needed.
- **Arena allocation**: allocate from contiguous regions, free all at once.
- **Manual memory**: programmer manages (rare in VMs).

## 7d. VM specialization

Some VMs specialize for specific domains:

- **JVM**: general-purpose, multi-language.
- **BEAM**: lightweight processes, distribution, fault tolerance.
- **WASM**: sandboxed, portable, fast.
- **LuaJIT**: tracing JIT for Lua.
- **V8**: JavaScript, Ignition + TurboFan.

## 8. Formal models of interpretation

Interpreters can be specified as state-transition systems. The classic **CEK machine** (Control, Environment, Continuation) models evaluation of a λ-calculus-like language:

```
⟨e, ρ, κ⟩  →  ⟨e', ρ', κ'⟩
```

where `e` is the expression being evaluated, `ρ` maps variables to values, and `κ` is the continuation (a stack of pending contexts like "the left operand of `+`"). Rules are small-step:

- **Value**: if `e` is a value, pop the next context from `κ`.
- **Lookup**: `⟨x, ρ, κ⟩ → ⟨ρ(x), ρ, κ⟩`.
- **Application**: `⟨(λx.e) v, ρ, κ⟩ → ⟨e, ρ[x↦v], κ⟩`.
- **Primitive**: `⟨e₁ + e₂, ...⟩` evaluates `e₁` to `v₁`, pushes continuation `v₁ + □`, then `e₂` to `v₂`, then applies `+`.

Real bytecode VMs are CEK machines in disguise: the operand stack *is* the continuation stack, the call stack holds frames (each frame = an environment + its own operand stack), and the program counter is the control component. Making this correspondence explicit is why concepts like "continuations" (call/cc in Scheme) and "coroutines" map cleanly onto VM machinery.

### Small-step vs. big-step semantics

- **Big-step**: `⟨e, ρ⟩ ⇓ v` relates a whole expression to its final value in one judgment. Simple to reason about, but cannot express *how far* evaluation got — needed for errors, divergence, and concurrency.
- **Small-step**: `⟨e, ρ⟩ → ⟨e', ρ'⟩` one reduction at a time. Models intermediate states, enabling proofs about partial evaluation, debugging semantics, and JIT correctness (a JIT-compiled method must simulate the same small-step sequence, possibly fused).

## 9. A worked bytecode trace

Consider stack-VM bytecode for `x = a + b * 2`:

```
  0  iload_1        ; push a
  3  iload_2        ; push b
  6  iconst_2       ; push 2
  7  imul           ; pop 2, pop b → push b*2
  8  iadd           ; pop (b*2), pop a → push a+b*2
  9  istore_0       ; pop → local 0 (x)
```

Trace through the operand stack (top at right):

```
iload_1   [a]
iload_2   [a, b]
iconst_2  [a, b, 2]
imul      [a, b*2]
iadd      [a+b*2]
istore_0  []   ; x = a+b*2
```

Notice the operand order: `iadd` pops the right operand first, then left, computes `left OP right`. Getting operand order wrong is the single most common interpreter bug — a worked trace like this is the cheapest verification.

### Register-machine equivalent (Lua-style)

```
MOVE  R3, R(a)
MUL   R4, R(b), K(2)   ; R4 = R(b) * 2
ADD   R3, R3, R4
MOVE  R(x), R3
```

The register form uses more instruction slots but each instruction names its destination explicitly — no implicit stack discipline, which is why register VMs map well onto native code and are preferred by tracing JITs.

## 10. Stack vs. register VMs: a careful comparison

| Property | Stack VM | Register VM |
|---|---|---|
| Instruction size | Small opcodes; operands implicit | Larger: opcode + register fields |
| Bytecode size | Smaller | Larger (but can pack registers) |
| Dispatch cost | One stack access per operand | Direct register file access |
| Verification | Track abstract stack depth | Track register liveness/types |
| JIT lowering | Must reconstruct SSA/dataflow from stack | SSA construction more direct |
| Code density | High | Lower |
| Examples | JVM, CLR, WASM | Lua, Dalvik, some WASM impls |

Empirically, the choice is second-order compared to dispatch mechanism and value representation: a well-tuned stack VM (JVM) beats a naive register VM. The historical result by Ershov and later confirmed by VM researchers is that register machines need fewer instructions but stack machines have smaller code footprint — relevant when bytecode size matters (mobile, WASM transmission).

## 11. Exceptions and continuations in VMs

### Exception handling

Bytecode VMs implement exceptions via handler tables attached to each method/frame:

- **JVM**: each method's `Code` attribute has an `exception_table` mapping `(start_pc, end_pc, handler_pc, catch_type)`. On throw, the runtime unwinds frames until it finds a matching handler.
- **WASM**: uses structured `try`/`catch`/`throw` (exception-handling proposal) or `trap` for runtime errors.
- **CPython**: `SETUP_FINALLY`-style opcodes push block handlers onto a block stack; `RAISE_VARARGS` unwinds.

Cost model: throwing is expensive (unwind + handler search); the design goal is that the *non-exceptional* path pays near-zero cost — hence table-based handlers rather than in-band checks everywhere.

### Continuations and coroutines

- **Delimited continuations** can be implemented by copying the operand stack + call stack segment into a heap object (as in Racket's VM).
- **Coroutines/generators** are implemented by suspending the frame: copy or move the frame to the heap and swap in another frame (Lua coroutines, Python generators, JS async).
- **BEAM** does this pervasively: every process has its own stack/heap, and `spawn`/`send` are cheap context switches — the VM is essentially a continuation-passing machine at the process level.

## 12. Threads and scheduling inside VMs

VMs differ wildly in their concurrency model:

- **JVM**: OS threads mapped 1:1 (or M:N historically via green threads); safepoints coordinate GC and deopt across threads.
- **V8**: single JS thread per isolate + worker threads; the event loop is not part of the VM proper.
- **BEAM**: preemptive, lightweight processes scheduled on a small pool of OS threads; reduction-counting preempts after a budget of function calls — this is why BEAM achieves massive concurrency without an OS thread per process.
- **WASM**: threads come via the threads proposal (shared linear memory + atomics); each thread is an OS thread.
- **CPython**: OS threads + GIL serializing bytecode execution (per-interpreter GIL work ongoing).

The VM's scheduler interacts with GC (safepoints), JIT (per-thread compilation queues), and I/O (epoll/kqueue integration in Node/V8, async in BEAM).

## 13. Bytecode design space revisited

Beyond stack/register, designers choose:

- **Instruction width**: fixed 1-byte opcode + operands (JVM) vs. packed 32-bit fields (Lua) vs. WASM's LEB128 variable-length encoding (compact; decode cost amortized by JIT).
- **Operand addressing modes**: implicit stack top, explicit register index, memory operand (WASM linear memory with static offset), constant pool index (JVM `ldc`).
- **Dynamic vs. static typing in bytecode**: typed bytecode (JVM/WASM) enables verification and speculative optimization; untyped bytecode (Lua) defers everything to runtime dispatch — cheaper to emit, harder to optimize.
- **Object model in bytecode**: whether bytecode has `invokevirtual`/`getfield` opcodes (JVM, CLR) or treats objects as just values manipulated by runtime calls (Lua, WASM keeps objects outside the linear memory).

## 13a. Implementation notes for a bytecode VM

Building a minimal bytecode VM surfaces decisions the specs hide:

### Frame layout

Each call frame needs: return address (or bytecode pointer), saved frame pointer, local variable slots, operand stack base, and (for exceptions) a pointer to the handler chain. Two layouts dominate:

- **Contiguous frames on a native stack** (CPython, Lua): cheap calls, but stack overflow is a real risk — VMs must check depth or use segmented stacks.
- **Heap-allocated frames** (BEAM processes, some coroutine implementations): frames can be moved by GC and captured as continuations; call/return is a pointer swap, slightly more expensive.

### The dispatch loop, concretely

A portable interpreter in C typically looks like:

```c
for (;;) {
    uint8_t op = *pc++;
    switch (op) {
        case OP_ADD: {
            Value b = pop(), a = pop();
            push(add(a, b));
            DISPATCH();   /* continue loop, or computed-goto tail call */
        }
        /* ... */
    }
}
```

The `DISPATCH` macro is where performance lives: on GCC/Clang it's `goto *dispatch_table[op]` (computed goto, a GNU extension); on MSVC it degrades to the `switch`. Superinstructions fuse `LOADK; ADD`-style pairs discovered by profiling bytecode streams.

### Memory and GC interaction

The interpreter must expose GC safe points: at every allocation and at loop back-edges, the GC needs to know where roots are. Precise VMs maintain stack maps per safepoint (which stack slots hold pointers); conservative VMs (Boehm) scan the whole stack and treat every word that looks like a pointer as a root — simpler, but retains garbage and can crash on interior pointers in some cases.

### Value representation recap

The three schemes from §7b have a practical ordering: tagged pointers (V8's Smi/pointer tagging, JVM's compressed oops) dominate because they make `Value` a single machine word — arithmetic on unboxed ints is a shift+mask, and GC can distinguish pointers from immediates without consulting the heap.

## 13b. Portability, sandboxing, and the WASM effect

The VM concept reached its logical endpoint with **WebAssembly**: a bytecode designed not for a specific language but as a *portable execution substrate*. WASM's significance for VM design:

- **Language-neutral**: any language can target WASM (C/C++ via Emscripten, Rust, Go, Python via Pyodide, even JVM bytecode via translators). The VM doesn't know or care about the source language.
- **Sandbox-by-construction**: linear memory + capability-based imports mean the security model is simpler than a browser plugin or native process — no syscalls, no ambient authority, only what the host explicitly provides.
- **Performance via JIT**: WASM's near-native speed comes entirely from JIT/AOT compilation; the bytecode itself is too low-level to interpret competitively. This validated the "bytecode as portable IR, native as execution" model at web scale.
- **Component model**: WASM is evolving toward composable modules with defined interfaces — essentially "shared libraries for the sandboxed web."

The broader trend: VMs are becoming *platforms* (WASM everywhere, JVM as a service runtime, BEAM as a distributed-systems substrate) rather than just language implementations. The interpreter is the kernel; everything else is userspace.

## 13c. VM security boundaries

A VM is a security boundary when it interprets *untrusted* bytecode:

- **Verification before execution**: JVM/WASM verify bytecode before any instruction runs — the verifier is the gatekeeper.
- **Memory isolation**: WASM's linear memory means even a fully compromised WASM module can't touch host memory outside its sandbox (barring VM bugs).
- **Resource limits**: VMs must bound stack depth, call depth, and (for WASM) memory growth — otherwise untrusted bytecode can DoS via infinite recursion or memory exhaustion. WASM's `memory.grow` is explicit and bounded; JVM's stack overflow throws `StackOverflowError`.
- **No ambient authority**: WASM modules get only imported functions the host provides; they can't `open()` files or spawn processes unless the host says so. This capability-based model is strictly safer than giving bytecode a syscall interface.
- **Timing side channels**: even sandboxed bytecode can leak information via execution timing — a reason high-security deployments add constant-time requirements or rate limiting.

The VM's security model is only as strong as its verifier and its isolation primitives — both must be correct, which is why bytecode verification is treated as a security-critical component, not just a sanity check.

### Case study: why WASM chose structured control flow

JVM bytecode allows arbitrary `goto`-style branches, which forces the verifier into fixpoint dataflow analysis (mitigated by stack-map frames). WASM's designers chose `block`/`loop`/`if` with labeled branches instead — a deliberate restriction that makes validation a single-pass type check and eliminates entire classes of verifier bugs. The lesson: **restricting the instruction set can be a security feature**, not just a simplicity trade-off. Every bytecode system makes this choice explicitly or implicitly.

## 14. Exercises

1. Hand-assemble and trace `z = (a - b) / (c + 1)` in both stack and register form; verify operand orders.
2. Implement a 10-instruction stack VM in Python; add division-by-zero and measure dispatch overhead vs. equivalent native code.
3. For the JVM, dump a `.class` file with `javap -c` and map each bytecode to its stack effect; compute the abstract stack depth at each point.
4. Research why WASM chose LEB128 operands: decode the trade-off between code size and interpreter decode speed.
5. Explain how a generator (`yield`) could be implemented on a stack VM: what state must be saved and restored?

## 15. Further reading

- *Crafting Interpreters* (Bob Nystrom) — the most accessible end-to-end interpreter construction book (tree-walk → bytecode VM → native).
- *Engineering a Compiler* (Cooper & Torczon) — VM design chapter with concrete architectures.
- *The Implementation of Functional Programming Languages* (Peyton Jones) — graph reduction and G-machine, the theoretical foundation for lazy/eval VMs.
- JVM Specification chapters 2 and 6; WebAssembly Core Specification; "The Implementation of Lua 5.3" (Lua.org technical report) for register-VM design rationale.
- "Understanding Virtual Machines" by Iain D. Craig — survey of interpreter architectures and dispatch techniques.

## 16. Summary

Interpreters and VMs are the execution engines of modern languages. Bytecode VMs provide portability and safety; JIT compilation provides performance. Understanding VM architecture, bytecode design, and dispatch mechanisms is essential for language implementers.
