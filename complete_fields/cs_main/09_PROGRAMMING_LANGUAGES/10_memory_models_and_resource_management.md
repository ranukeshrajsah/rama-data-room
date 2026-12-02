---
id: pl-memory-models
title: "Memory Models and Resource Management: Ownership, Garbage Collection, and Manual Control"
domain: programming_languages
subdomain: runtime
target_field: 09_PROGRAMMING_LANGUAGES
abstract: "Treatise on memory models and resource management strategies in programming languages: manual memory management, garbage collection (reference counting, tracing), ownership and borrowing (Rust), linear types, arena allocators, and the safety/performance trade-offs each entails. Surveys C, Java, Python, Rust, and Haskell approaches."
keywords: [memory-model, garbage-collection, ownership, rust, manual-memory, reference-counting, linear-types]
agent: agent_langs_compilers
verification_status: primary_sources_reviewed
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources:
  - "Jones, Hosking, Moss — The Garbage Collection Handbook"
  - "Matsakis — The Rustonomicon"
  - "Bentley — Programming Pearls (memory allocation)"
evidence_class: widely_accepted_practice
related: [pl-type-systems, pl-runtime-systems, comp-garbage-collection]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/09_PROGRAMMING_LANGUAGES/10_memory_models_and_resource_management.md
document_type: document
last_reviewed: 2026-11-24
---

# Memory Models and Resource Management: Ownership, Garbage Collection, and Manual Control






## 1. The memory management problem

Programs need memory for data structures. The question is: who is responsible for allocating and deallocating it? The answer defines a language's memory model — its contract between programmer and runtime about memory safety, performance, and resource usage.

Three broad approaches:

1. **Manual memory management**: programmer allocates and frees (C, C++).
2. **Automatic memory management**: runtime tracks and reclaims (Java, Python, Haskell).
3. **Ownership-based management**: compiler checks rules at compile time (Rust).

## 2. Manual memory management

C requires explicit `malloc`/`free`; C++ adds `new`/`delete` and RAII (Resource Acquisition Is Initialization). The programmer controls:

- **When** memory is allocated.
- **When** it is freed.
- **Who** owns it.

**Benefits**: maximum control, predictable performance, no runtime overhead.
**Costs**: memory leaks, use-after-free, double-free, buffer overflows — the source of most security vulnerabilities in C/C++.

RAII in C++ mitigates this: constructors acquire resources, destructors release them. Smart pointers (`unique_ptr`, `shared_ptr`) automate memory management while preserving manual control.

## 3. Garbage collection

Garbage collection (GC) automatically reclaims unreachable memory. The runtime tracks object references and frees objects no longer reachable.

### Reference counting

**Reference counting** maintains a count of references to each object. When count reaches zero, object is freed.

- **Pros**: immediate reclamation, deterministic, simple.
- **Cons**: cannot handle cycles (need cycle detection), overhead on every assignment.

Used in Python, Swift, Objective-C, and many C++ libraries.

### Tracing garbage collection

**Tracing GC** periodically traverses object graphs from roots (stack, globals, registers) to find reachable objects. Unreachable objects are reclaimed.

Algorithms:

- **Mark-sweep**: mark reachable, sweep unmarked. Simple but causes fragmentation.
- **Mark-compact**: mark, then compact live objects. Reduces fragmentation but expensive.
- **Copying**: copy live objects to new space. Fast but requires 2x memory.
- **Generational**: separate young/old objects; collect young more often. Most modern GCs use this.

**Pros**: handles cycles, amortized cost, no programmer burden.
**Cons**: pause times (stop-the-world), memory overhead, non-determinism.

Used in Java (HotSpot), .NET (CLR), Go, Haskell, and most managed languages.

## 4. Ownership and borrowing (Rust)

Rust's ownership system enforces memory safety at compile time without GC:

- **Ownership**: each value has exactly one owner.
- **Borrowing**: references can be shared (`&`) or mutable (`&mut`), but not both at once.
- **Lifetimes**: compiler checks that references don't outlive their referents.

This prevents:

- **Use-after-free**: can't use a value after it's moved or dropped.
- **Data races**: `&mut` guarantees exclusive access.
- **Memory leaks**: ownership ensures deallocation (though leaks are possible via `mem::forget`).

**Benefits**: C-like performance with memory safety.
**Costs**: steep learning curve, borrow checker complexity, sometimes requires restructuring code.

## 5. Linear types and uniqueness

**Linear types** ensure values are used exactly once. Rust's ownership is a form of linear typing. Other languages:

- **Clean**: uniqueness types.
- **Haskell**: `LinearTypes` extension.
- **Koka**: linear types for effect tracking.

Linear types enable safe resource management (files, sockets) without runtime checks.

## 6. Arena and pool allocators

**Arena allocators** allocate from a contiguous region, freed all at once. Useful for:

- **Game engines**: per-frame allocations.
- **Compilers**: AST nodes, symbol tables.
- **Short-lived objects**: request-scoped data.

**Pool allocators** reuse fixed-size blocks, reducing fragmentation and improving cache locality.

## 7. Comparison and trade-offs

| Approach | Safety | Performance | Complexity | Determinism |
|---|---|---|---|---|
| Manual | Low | High | High | High |
| GC | High | Medium | Low | Low |
| Ownership | High | High | High | High |

The choice depends on domain:

- **Systems programming**: manual or ownership (C, Rust).
- **Application development**: GC (Java, Python, Go).
- **Real-time systems**: manual or ownership (avoid GC pauses).
- **Safety-critical**: ownership or verified manual (Rust, SPARK/Ada).

## 8a. Garbage collection algorithms in depth

### Mark-sweep details

The classic tracing GC:

1. **Mark**: DFS/BFS from roots, mark reachable objects (set mark bit).
2. **Sweep**: iterate heap, free unmarked objects, clear mark bits.

**Problems**: fragmentation (free memory scattered), stop-the-world pauses (entire heap traversed).

### Mark-compact details

After marking, **compact** live objects to eliminate fragmentation:

1. Compute new addresses for live objects.
2. Update all references.
3. Move objects.

**Cost**: expensive (all live objects moved), but eliminates fragmentation.

### Copying details

Divide heap into two **semispaces**:

1. Allocate in "from-space".
2. When full, copy live objects to "to-space" (tracing).
3. Swap spaces.

**Benefits**: fast (only live objects copied), no fragmentation, good cache locality.
**Costs**: requires 2x memory, copying overhead proportional to live data.

### Generational details

Observation: **most objects die young**. Exploit this:

- **Young generation**: new objects allocated here, collected frequently (copying or mark-sweep).
- **Old generation**: survivors promoted here, collected rarely (mark-sweep or mark-compact).
- **Remembered set**: tracks old→young references for efficient young collection.
- **Write barrier**: records writes to old objects that point to young objects.

**Benefits**: efficient (young collection is cheap), amortized cost.
**Costs**: write barrier overhead, remembered set maintenance, promotion policy complexity.

## 8b. Memory allocators in depth

Even with GC, allocation strategy matters:

### Bump/pointer allocation

Allocate by incrementing a pointer — fastest possible, no free list. Used in arenas, young generations, bump allocators.

### Free lists

Maintain lists of free blocks by size. Simple but fragmentation-prone.

### Slab allocators

Pre-allocate fixed-size slabs for common object sizes. Reduces fragmentation, improves cache locality. Used in kernels, game engines.

### Size-class allocators

Round sizes to power-of-2 classes (8, 16, 32, 64, ... bytes). Balances fragmentation vs. waste. Used in jemalloc, tcmalloc, mimalloc.

### Thread-local allocation

Each thread gets its own allocator/arena — eliminates contention. Used in mimalloc, jemalloc, Go's mcache.

## 8c. Ownership in depth: Rust's borrow checker

Rust's ownership system is worth understanding in detail:

- **Ownership**: each value has exactly one owner; when owner goes out of scope, value is dropped.
- **Move semantics**: assignment transfers ownership (`let y = x` moves `x`).
- **Borrowing**: `&T` (shared) or `&mut T` (exclusive) create temporary references without transferring ownership.
- **Lifetimes**: compiler ensures references don't outlive their referents (`'a`, `'static`).
- **Interior mutability**: `RefCell`, `Cell`, `Mutex` allow mutation through shared references safely.

The borrow checker's rules:

1. You can have many `&T` or one `&mut T`, never both.
2. `&mut T` can't be aliased.
3. References must be valid for their lifetime.

These rules prevent data races, use-after-free, and double-free at compile time. The cost: some valid programs are rejected (e.g., self-referential structs), requiring `unsafe` or restructuring.

## 8d. Memory safety beyond ownership

Other approaches to memory safety:

- **Capabilities**: object-capability languages (E, Caja) restrict authority.
- **Region-based memory**: Cyclone, Rust's lifetimes — track regions where references are valid.
- **Escape analysis**: JVM, Go — determine if objects escape, allocate on stack if not.
- **Pool allocators**: custom allocators for specific patterns.

## 9a. Manual memory management pitfalls

C/C++ manual memory management is powerful but dangerous:

- **Memory leaks**: allocated but never freed — `malloc` without `free`.
- **Use-after-free**: accessing freed memory — dangling pointer.
- **Double-free**: freeing same memory twice — heap corruption.
- **Buffer overflow**: writing past array bounds — security vulnerability.
- **Uninitialized memory**: reading garbage values.

Tools to mitigate:

- **Valgrind/AddressSanitizer**: detect memory errors at runtime.
- **Static analyzers**: clang-tidy, Coverity, cppcheck.
- **Smart pointers** (C++): `unique_ptr`, `shared_ptr`, `weak_ptr` automate ownership.
- **RAII**: constructors acquire, destructors release — guarantees cleanup.

## 9b. GC algorithms comparison

| Algorithm | Pause Time | Throughput | Memory Overhead | Complexity |
|---|---|---|---|---|
| Reference counting | None | Medium | Low | Low |
| Mark-sweep | High | High | Medium | Medium |
| Mark-compact | High | Medium | Medium | Medium |
| Copying | Medium | High | High | Medium |
| Generational | Low | High | Medium | High |
| Concurrent | Low | Medium | High | High |

## 9c. Ownership in depth: Rust's borrow checker

Rust's ownership system is worth understanding in detail:

- **Ownership**: each value has exactly one owner; when owner goes out of scope, value is dropped.
- **Move semantics**: assignment transfers ownership (`let y = x` moves `x`).
- **Borrowing**: `&T` (shared) or `&mut T` (exclusive) create temporary references without transferring ownership.
- **Lifetimes**: compiler ensures references don't outlive their referents (`'a`, `'static`).
- **Interior mutability**: `RefCell`, `Cell`, `Mutex` allow mutation through shared references safely.

The borrow checker's rules:

1. You can have many `&T` or one `&mut T`, never both.
2. `&mut T` can't be aliased.
3. References must be valid for their lifetime.

These rules prevent data races, use-after-free, and double-free at compile time. The cost: some valid programs are rejected (e.g., self-referential structs), requiring `unsafe` or restructuring.

## 9d. Memory safety beyond ownership

Other approaches to memory safety:

- **Capabilities**: object-capability languages (E, Caja) restrict authority.
- **Region-based memory**: Cyclone, Rust's lifetimes — track regions where references are valid.
- **Escape analysis**: JVM, Go — determine if objects escape, allocate on stack if not.
- **Pool allocators**: custom allocators for specific patterns.

## 10. Garbage collection algorithms in depth

GC is not a single technique but a family of algorithms with different trade-offs. Understanding the major approaches clarifies when each is appropriate.

**Mark-and-sweep.** The classic GC algorithm: traverse all roots (stack, registers, globals), mark reachable objects, then sweep unmarked objects to reclaim memory. Simple but has two problems: it requires stopping the world (all threads paused) during collection, and it fragments memory over time (free list management). Mark-sweep is used in some embedded systems and as a component of more sophisticated collectors.

**Copying collection.** Objects are copied from "from-space" to "to-space" during collection; only live objects are copied, and the spaces are swapped. This eliminates fragmentation (allocation is just a pointer bump) and is fast, but requires twice the memory (both spaces must exist) and updating all pointers during copying. Copying collectors are used in young generations of generational collectors and in some research languages.

**Generational collection.** The dominant modern approach: objects are divided into generations based on age. Young objects (recently allocated) are collected frequently with a copying collector (most objects die young — the "generational hypothesis"); old objects are collected infrequently with a mark-sweep or mark-compact collector. This reduces pause times dramatically because most collections only scan the young generation. Used by HotSpot JVM, .NET CLR, and most production GCs.

**Concurrent and incremental collection.** To reduce pause times, modern GCs do most work concurrently with the application: incremental collection spreads marking across time slices; concurrent marking lets the mutator run while the collector marks; concurrent sweeping reclaims memory without stopping the world. The goal is to keep pause times under a few milliseconds — critical for interactive applications and real-time systems. ZGC (Java) and Shenandoah achieve sub-millisecond pauses through concurrent compaction and region-based collection.

**Reference counting.** Instead of tracing, reference counting maintains a count of references to each object; when the count drops to zero, the object is freed immediately. This has no pause times and predictable performance, but has problems: cycles leak (objects referencing each other never reach zero), and reference count updates add overhead to every assignment. Reference counting is used in Swift (with cycle detection), Objective-C (legacy), and some embedded systems. Python uses reference counting plus a cycle collector for cyclic garbage.

## 11. Ownership and borrowing: Rust's approach

Rust's ownership system is a fundamentally different approach: instead of runtime GC or manual management, Rust enforces memory safety at compile time through ownership rules.

**Ownership rules.** Each value has exactly one owner; when the owner goes out of scope, the value is dropped. Ownership can be *moved* (transferred) or *borrowed* (temporarily accessed). Borrowing has two forms: immutable borrows (`&T`, multiple allowed) and mutable borrows (`&mut T`, exclusive). The borrow checker enforces that mutable borrows don't overlap with other borrows, preventing data races at compile time.

**Lifetimes.** Lifetimes are Rust's mechanism for tracking how long references are valid. The compiler uses lifetimes to ensure that references don't outlive the data they point to — preventing use-after-free without runtime checks. Lifetimes are usually inferred, but complex cases require explicit annotations (`fn foo<'a>(x: &'a str) -> &'a str`). The lifetime system is powerful but adds cognitive overhead — Rust's "borrow checker fights" are a well-known pain point.

**RAII in Rust.** Rust's `Drop` trait implements RAII (Resource Acquisition Is Initialization): resources are acquired in constructors and released in `Drop::drop`, which runs when the value goes out of scope. This ensures cleanup even on early returns and panics. RAII is Rust's mechanism for managing not just memory but any resource: file handles, locks, network connections.

**Comparison with GC and manual management.** Rust's approach offers memory safety without GC pause times and without manual `free` calls. The cost is compile-time complexity: the borrow checker can reject valid programs, lifetime annotations can be verbose, and some patterns (e.g., self-referential structs) require unsafe code. Rust demonstrates that memory safety can be a compile-time property, not just a runtime one — a profound shift in how we think about resource management.

## 12. Manual memory management and RAII

Before GC and ownership, manual memory management was the norm, and its patterns still influence modern languages.

**malloc/free and its discontents.** C's `malloc`/`free` requires programmers to manually allocate and deallocate memory. This is powerful (full control over allocation strategy) but error-prone: forgetting to `free` leaks memory; freeing twice corrupts the heap; using after `free` is undefined behavior. These bugs are the source of most security vulnerabilities in C/C++ code — buffer overflows, use-after-free, double-free.

**RAII in C++.** C++ introduced RAII (Resource Acquisition Is Initialization) as a solution: bind resource lifetime to object lifetime. A class's constructor acquires the resource; its destructor releases it. When the object goes out of scope (including on exceptions), the destructor runs automatically. This eliminates most manual memory management: `std::unique_ptr`, `std::shared_ptr`, `std::vector`, and `std::string` all use RAII internally. C++'s RAII is so effective that modern C++ code rarely uses raw `new`/`delete` — the `auto_ptr` → `unique_ptr` → `shared_ptr` evolution shows the refinement of ownership semantics.

**Custom allocators.** Even with RAII, C++ allows custom allocators: objects can specify how they're allocated (pool allocators, arena allocators, stack allocators). This is essential for performance-critical code (games, real-time systems) where allocation strategy matters. However, custom allocators add complexity and can introduce bugs if not used carefully.

**The C approach: manual but simple.** C's manual memory management is sometimes defended as "honest" — you see exactly what's happening. This is true for embedded systems and performance-critical code where GC pause times are unacceptable. But for most applications, the safety benefits of GC or ownership outweigh the performance cost of manual management. The trend is toward safer defaults with escape hatches for performance-critical paths.

## 13. Memory management beyond the heap

Not all memory management is about heap allocation — stack, static, and custom allocators matter too.

**Stack allocation.** Stack-allocated memory is automatically freed when the function returns — no GC, no manual `free`, no leaks. This is why languages encourage stack allocation for small, short-lived objects. C++'s `std::array`, Rust's arrays, and Go's value types all use stack allocation when possible. Escape analysis (in JVM, Go) can move heap allocations to the stack if the object doesn't escape the function — a key optimization.

**Static allocation.** Static memory (globals, constants) is allocated at compile time and lives for the program's duration. This is simple and fast but inflexible — you can't create dynamic numbers of static objects. Static allocation is used for configuration, lookup tables, and embedded systems where dynamic allocation is restricted.

**Arena and pool allocators.** For specific allocation patterns, custom allocators can dramatically improve performance: arena allocators allocate from a large block and free everything at once (useful for request-scoped allocations); pool allocators pre-allocate fixed-size blocks (useful for objects of the same size). These are used in games, real-time systems, and high-performance servers where allocation is a bottleneck.

**Memory-mapped files and shared memory.** For large data sets or inter-process communication, memory-mapped files and shared memory provide direct access to file or shared memory as if it were RAM. This is used in databases, scientific computing, and high-performance computing where copying data is expensive.

## 14. Memory management in embedded and real-time systems

Embedded and real-time systems have unique memory management constraints that shape language design.

**No dynamic allocation.** Many embedded systems prohibit dynamic memory allocation entirely: no heap, no `malloc`, no GC. This is because allocation can fail unpredictably, fragment memory, and introduce unbounded latency. Languages for embedded (C, Rust with `no_std`, Ada) support static allocation only: all memory is allocated at compile time or on the stack. This requires careful design — fixed-size buffers, static pools, and compile-time bounds checking.

**Deterministic memory.** Real-time systems require predictable memory usage: no GC pauses, no allocation failures, no unexpected memory growth. This rules out GC and dynamic allocation; manual memory management or ownership systems (Rust) are required. C++'s `-fno-exceptions` and `-fno-rtti` flags, Rust's `no_std`, and Ada's bounded types all support deterministic memory.

**Memory-mapped I/O.** Embedded systems often use memory-mapped I/O: hardware registers are accessed as memory locations. Languages provide mechanisms for this: C's pointer arithmetic, Rust's `unsafe` and memory-mapped structs, Ada's `volatile` and address types. This requires careful memory management — incorrect access can crash the system or corrupt hardware state.

**Fragmentation and wear leveling.** Embedded systems with flash memory face additional constraints: flash has limited write cycles (wear leveling required), and fragmentation is worse because erasing is block-based. Custom allocators and file systems (littlefs, SPIFFS) handle these constraints, but they add complexity.

## 15. Summary

Memory management is a fundamental language design decision affecting safety, performance, and programmer productivity. Manual management offers control but risks bugs; GC offers safety but costs performance and determinism; ownership offers both but at the cost of complexity. Understanding these trade-offs is essential for choosing languages and designing systems.
