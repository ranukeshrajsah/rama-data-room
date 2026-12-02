---
id: web-015
title: "WebAssembly: Near-Native Performance in the Browser"
domain: internet_and_web
subdomain: web_platform
abstract: "WebAssembly (Wasm): the binary instruction format for the web, its sandboxed execution model, language support (C, Rust, Go, AssemblyScript), the JS/Wasm boundary, WASI for server-side, and real-world applications (games, video editing, Figma, AutoCAD)."
keywords: [WebAssembly, Wasm, binary, sandbox, WASI, performance, Figma, near-native, compilation]
agent: agent_networks_web
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["WebAssembly Core Specification (W3C)", "WebAssembly System Interface (WASI)", "Mozilla Hacks, 'WebAssembly: A New Hope for the Web'", "Figma engineering blog", "Rust Wasm book"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/20_INTERNET_AND_WEB/15_webassembly.md
document_type: document
last_reviewed: 2026-11-25
---

# WebAssembly: Near-Native Performance in the Browser

## 1. What WebAssembly is

WebAssembly (Wasm) is a **binary instruction format** for a stack-based virtual machine — a low-level, portable compilation target that runs at near-native speed in browsers and other environments. It enables running code written in C, C++, Rust, Go, AssemblyScript, and other languages on the web.

Wasm is not a replacement for JavaScript — it's a complement. JS handles DOM, events, and web APIs; Wasm handles compute-intensive tasks where JS is too slow.

## 2. Why WebAssembly exists

JavaScript is optimized for web development but has performance limits:

- **Interpreted/JIT**: JS runs in an interpreter or JIT compiler — fast but not native.
- **Dynamic typing**: type checks at runtime add overhead.
- **Garbage collection**: GC pauses affect performance.
- **Single-threaded**: limited parallelism (though Workers help).

WebAssembly provides:

- **Near-native speed**: compiled to machine code, optimized by the browser's Wasm engine.
- **Static typing**: types known at compile time — better optimization.
- **Sandboxed**: runs in a secure sandbox — can't access OS directly.
- **Portable**: binary format runs on any Wasm runtime.

## 3. The Wasm execution model

### 3.1 Binary format

Wasm modules are binary files (`.wasm`) containing:

- **Type section**: function signatures.
- **Function section**: function definitions.
- **Table section**: function reference tables (for indirect calls).
- **Memory section**: linear memory (byte array).
- **Global section**: global variables.
- **Export section**: functions/memory/tables exported to JS.
- **Code section**: function bodies (Wasm bytecode).

### 3.2 Linear memory

Wasm has a single linear memory — a contiguous byte array. All data lives here; JS can't directly access it (only through Wasm exports). This sandboxing prevents memory corruption attacks.

### 3.3 Stack machine

Wasm is a stack-based VM — operations push/pop values from a stack. This simple model enables fast interpretation and compilation.

## 4. The JS/Wasm boundary

Wasm modules export functions that JS can call:

```javascript
// Load Wasm module
const wasmCode = await fetch('module.wasm');
const wasmModule = await WebAssembly.instantiate(wasmCode);

// Call exported function
const result = wasmModule.instance.exports.add(2, 3); // 5
```

JS can pass numbers, and (with reference types) objects/arrays — but complex data requires serialization (JSON, binary). The boundary has overhead — minimize calls for performance.

## 5. Language support

Wasm compiles from multiple languages:

- **C/C++**: Emscripten toolchain — mature, large ecosystem.
- **Rust**: `wasm-pack` — excellent Wasm support, memory safety.
- **Go**: `GOOS=js GOARCH=wasm` — compiles to Wasm.
- **AssemblyScript**: TypeScript-like syntax that compiles to Wasm — familiar for JS developers.
- **Python**: Pyodide — CPython compiled to Wasm.

## 6. WASI: Wasm outside the browser

**WASI (WebAssembly System Interface)** extends Wasm beyond browsers — provides system calls (file I/O, network, time) for server-side and edge computing:

- **Node.js**: Wasm modules can run in Node.js with WASI.
- **Edge computing**: Cloudflare Workers, Fastly Compute — Wasm for serverless at the edge.
- **Serverless**: AWS Lambda supports Wasm runtimes.
- **IoT/embedded**: Wasm for portable, sandboxed code.

## 7. Real-world applications

- **Figma**: the design tool's entire rendering engine is Wasm — near-native performance for complex graphics.
- **AutoCAD Web**: CAD software compiled to Wasm — runs in browser.
- **Video editing**: FFmpeg compiled to Wasm — video processing in browser.
- **Games**: Unity, Unreal Engine export to Wasm — browser games.
- **Image processing**: Photoshop Web, photo editors — compute-intensive tasks.
- **Scientific computing**: numerical simulations, ML inference.

## 8. Performance characteristics

- **Speed**: 70–90% of native for compute-intensive tasks — much faster than JS.
- **Startup**: faster than JS for large programs — no parsing overhead.
- **Memory**: Wasm memory is sandboxed — can't corrupt host memory.
- **Parallelism**: Wasm threads (SharedArrayBuffer) enable multi-threading.

## 9. Limitations

- **DOM access**: Wasm can't directly manipulate DOM — must call JS.
- **Garbage collection**: Wasm has no GC — languages manage memory manually (Rust) or via JS interop.
- **Binary size**: Wasm modules can be large — optimization needed.
- **Browser support**: universal in modern browsers but older browsers lack support.
- **Debugging**: harder than JS — source maps help but debugging is complex.

## 10. The future of Wasm

- **Component model**: composable Wasm modules — like microservices for Wasm.
- **WASI preview 2**: richer system interface — networking, threads.
- **GC proposal**: garbage collection for Wasm — languages like Kotlin/Swift.
- **JS Promise Integration**: async Wasm — better JS interop.
- **WebGPU**: GPU compute via Wasm — ML inference, physics simulations.

## 11. The Wasm Binary Format in Detail

### 11.1 Module structure

A `.wasm` file is a binary module with a header (`\0asm` magic + version) followed by **sections** — each a length-prefixed block:

- **Type section (1)**: function signatures — parameter and result types (`i32`, `i64`, `f32`, `f64`, and reference types `funcref`/`externref`).
- **Import section (2)**: functions, tables, memories, globals imported from the host (JS, WASI).
- **Function section (3)**: type indices for each function defined in the module.
- **Table section (4)**: `funcref` tables for indirect calls (`call_indirect`).
- **Memory section (5)**: linear memory declarations (min/max pages, 64 KiB each).
- **Global section (6)**: immutable/mutable globals.
- **Export section (7)**: names for functions, memories, globals, tables exposed to the host.
- **Start section (8)**: function run automatically on instantiation.
- **Element section (9)**: table initialization (function references).
- **Code section (10)**: function bodies — the actual bytecode.
- **Data section (11)**: linear memory initialization (static data).
- **Custom sections**: name section (debugging), source maps, producer info — ignored by validators.

### 11.2 Value types and instructions

Wasm is stack-based: instructions push/pop values on an implicit operand stack. Core instructions include `i32.add`, `i64.mul`, `f64.div`, `local.get`/`local.set`, `global.get`, `call`/`call_indirect`, `if`/`else`/`end`, `loop`/`block`/`br`, `memory.load`/`memory.store`, and `memory.size`/`memory.grow`. The type system is strict — `i32` and `i64` don't implicitly convert, and all branches must produce compatible stack types (validated statically).

### 11.3 Validation and compilation

Before execution, the module is **validated**: type checking, control-flow integrity (br targets must match block types), memory bounds (all accesses must be provably in-bounds or trap), and function table integrity. Validation is fast (linear in module size) and guarantees safety — a validated module cannot access memory outside its linear memory, call invalid functions, or violate type safety. This is what makes Wasm safe to run untrusted code.

## 12. The JS/Wasm Boundary in Detail

### 12.1 The JS API

```javascript
// Fetch and compile
const bytes = await fetch('module.wasm').then(r => r.arrayBuffer());
const module = await WebAssembly.compile(bytes);  // or compileStreaming for streaming

// Instantiate with imports
const instance = await WebAssembly.instantiate(module, {
  env: {
    memory: new WebAssembly.Memory({ initial: 1 }),
    log: (msg) => console.log(msg)
  }
});

// Call exported functions
const result = instance.exports.add(2, 3);  // returns number or BigInt
```

- `WebAssembly.compile`/`instantiate` — async compilation (streaming for faster startup).
- `WebAssembly.Module`/`Instance` — compiled module and its runtime state (memory, globals, exported functions).
- `WebAssembly.Memory` — linear memory shared between JS and Wasm (JS sees it as `ArrayBuffer`/`SharedArrayBuffer`).
- `WebAssembly.Table` — function reference table for `call_indirect`.
- `WebAssembly.Global` — mutable global accessible from both sides.

### 12.2 Data exchange

JS↔Wasm boundary crossing has cost: each call marshals arguments (numbers → Wasm types) and returns values. For bulk data, Wasm reads/writes linear memory directly (JS writes to `memory.buffer`, Wasm reads it) — this is how large data transfers avoid per-element call overhead. Strings require manual encoding (UTF-8 into memory) — a known ergonomic gap addressed by `wasm-bindgen` and component-model stringref proposals.

### 12.3 wasm-bindgen and the component model

`wasm-bindgen` (Rust) generates JS glue code for ergonomic interop — strings, slices, and complex types without manual memory management. The **component model** (in development) generalizes this: Wasm components can import/export typed interfaces (functions, values, types) with automatic marshalling — essentially "Wasm modules with interfaces," enabling composable Wasm systems.

## 13. Compilation Pipeline and Toolchain

### 13.1 From source to Wasm

- **C/C++**: Emscripten (LLVM → Wasm) — the original toolchain; provides libc, filesystem shims, and JS glue.
- **Rust**: `rustc --target wasm32-unknown-unknown` or `wasm32-wasi` — direct Wasm output; `wasm-bindgen` for JS interop; `wasm-pack` for packaging.
- **Go**: `GOOS=js GOARCH=wasm` — compiles to Wasm with JS runtime support.
- **AssemblyScript**: TypeScript-like syntax that compiles directly to Wasm — no JS runtime needed.
- **Kotlin/Swift**: experimental Wasm targets via LLVM.

### 13.2 Optimization

Wasm binaries are optimized by the engine's tiered compiler (V8's Liftoff baseline → TurboFan optimizing; similar tiers in JSC/SpiderMonkey). Ahead-of-time tools (Binaryen, wasm-opt) can optimize the binary before shipping — smaller size, better performance. Size optimization matters: a "hello world" Rust→Wasm binary can be 100KB+; stripping and optimization reduce it to ~10-20KB.

### 13.3 Debugging

Wasm debugging uses source maps (mapping Wasm offsets to source lines) and browser DevTools — Chrome DevTools supports Wasm debugging with breakpoints, stepping, and variable inspection. `wasm-gdb`/`lldb` provide native-style debugging for WASI binaries.

## 14. WASI: Wasm Outside the Browser

WASI (WebAssembly System Interface) extends Wasm to server-side and edge computing by providing **capability-based system calls**: filesystem access, sockets, clocks, random — but only what the host explicitly grants. This is a security model: a WASI module can't access anything not in its capability set, unlike native code which has full process access.

WASI preview 1 provides basic I/O; preview 2 (in development) adds richer interfaces — networking, threads, component-model composition. WASI runtimes (Wasmtime, Wasmer, WasmEdge) run Wasm modules server-side with near-native performance and strong sandboxing — used for plugins, edge functions (Cloudflare Workers), and secure multi-tenant execution.

## 15. Performance: The Real Numbers

### 15.1 Where Wasm wins

- **Compute-intensive tasks**: image/video processing, physics simulations, crypto, compression — typically 1.5–3× faster than optimized JS, approaching native speed (70–90% of native in benchmarks).
- **Predictable performance**: Wasm has no JIT warmup variability — performance is consistent from first call.
- **Memory efficiency**: linear memory is a flat array — no GC overhead for Wasm heap (though GC proposal adds managed objects).

### 15.2 Where Wasm doesn't help

- **DOM manipulation**: Wasm can't touch the DOM directly — JS↔Wasm calls for DOM ops are slower than pure JS.
- **Small tasks**: call overhead dominates — Wasm wins only when the computation is large enough to amortize boundary crossing.
- **Startup time**: compiling Wasm takes time — for small modules, JS may be faster overall.

### 15.3 Real-world benchmarks

Figma's engineering blog documented ~3× faster rendering with Wasm vs their previous JS+WebGL approach. AutoCAD Web uses Wasm to run the full AutoCAD engine in the browser — impossible in pure JS. Video editors (Clipchamp, Photopea) use Wasm for codec implementations — FFmpeg compiled to Wasm runs at near-native speed for transcoding.

## 16. Security Model

Wasm's sandbox is its core security property:

- **Linear memory isolation**: Wasm can only access its own linear memory — no pointers to host memory, no arbitrary memory access.
- **Type safety**: validated modules can't call invalid functions or violate type constraints.
- **Capability-based imports**: Wasm can only call functions the host explicitly provides — no syscall access unless imported.
- **No eval**: Wasm can't generate code at runtime — no JIT spraying attacks.

This makes Wasm safe for running untrusted code — plugins, user-uploaded modules, multi-tenant execution — without full process isolation. Spectre-class side channels are a remaining concern (shared memory timing attacks), mitigated by site isolation and process separation.

## 17. Exercises and Further Reading

**Exercises.** (a) Explain why Wasm's linear memory model is both a performance feature (flat array, no pointer chasing) and a security feature (bounds-checked access). (b) Compare the JS↔Wasm boundary cost for calling a function 1M times vs passing a 1MB buffer once — which is more efficient and why? (c) Design a WASI module that reads a file and returns its size — what capabilities must the host grant? (d) Why does Rust→Wasm produce larger binaries than C→Wasm for "hello world," and how does optimization reduce it? (e) A game engine uses Wasm for physics but JS for rendering — is this the right architecture? Justify.

**Further Reading.** The WebAssembly Core Specification (W3C) is normative; *Rust and WebAssembly* book (rustwasm book) covers the Rust toolchain; Emscripten docs cover C/C++; wasm-bindgen docs cover JS interop; WASI docs (bytecodealliance.org) cover system interfaces; Figma's engineering blog has detailed Wasm performance posts.

## 18. Advanced Wasm Features

### 18.1 SIMD (Single Instruction Multiple Data)

Wasm SIMD adds 128-bit vector instructions (`v128`, `i8x16`, `f32x4`, etc.) for parallel data processing — image filters, matrix math, audio processing. This is the difference between scalar Wasm (one value at a time) and vectorized Wasm (16 bytes at once). Supported in all major browsers; critical for graphics and ML workloads.

### 18.2 Threads and Atomics

Wasm threads (via `SharedArrayBuffer` + `Atomics`) enable shared-memory multithreading — Wasm modules can spawn worker threads sharing linear memory. This brings near-native parallelism to the browser for compute-intensive tasks (ray tracing, video encoding). Requires COOP/COEP headers for `SharedArrayBuffer` access — a security requirement to prevent Spectre side channels.

### 18.3 Garbage Collection (GC proposal)

The Wasm GC proposal adds managed heap objects with garbage collection — bringing languages like Kotlin, Swift, and Dart (which need GC) to Wasm without shipping their own runtime. Currently in browsers behind flags; will complete the "any language to Wasm" story.

### 18.4 Reference types and function references

`externref`/`funcref` allow Wasm to hold references to host objects (JS values, functions) — enabling richer interop without marshalling everything through linear memory. Combined with the component model, this makes Wasm modules composable like microservices.

### 18.5 Exception handling

Wasm exception handling (`try`/`catch`/`throw`) brings structured exceptions to Wasm — previously only available via JS interop or setjmp/longjmp patterns. Standardized and shipping in browsers.

## 19. Wasm vs JS vs Native: The Trade-off Space

| Dimension | JavaScript | WebAssembly | Native (non-web) |
|---|---|---|---|
| Performance | JIT-dependent, variable | Consistent, near-native | Native speed |
| Startup | Fast (interpreted) | Slower (compile) | Instant |
| Memory | GC-managed, safe | Linear memory, safe | Unsafe, manual |
| Ecosystem | Huge (npm) | Growing (crates, packages) | Native libraries |
| Interop | DOM, browser APIs | Via JS boundary | OS APIs |
| Security | Sandboxed | Sandboxed (stronger) | Full process access |

The right choice depends on workload: JS for UI/logic/DOM, Wasm for compute-heavy kernels, native for maximum performance/control.

## 20. Worked Example: Compiling Rust to Wasm

```rust
// src/lib.rs
#[no_mangle]
pub extern "C" fn fibonacci(n: u32) -> u64 {
    match n {
        0 => 0,
        1 => 1,
        _ => fibonacci(n - 1) + fibonacci(n - 2),
    }
}
```

Build: `wasm-pack build --target web` produces:
- `pkg/` directory with `.wasm` binary + JS glue (`wasm_bindgen`).
- The JS glue handles instantiation, memory management, and exports `fibonacci` as a callable function.

Usage in JS:
```javascript
import init, { fibonacci } from './pkg/wasm_project.js';
await init();
console.log(fibonacci(40));  // ~1023341558, near-native speed
```

For a recursive Fibonacci, Wasm is ~10-50× faster than interpreted JS and ~2-5× faster than JIT-optimized JS (which eventually optimizes but has warmup overhead). For iterative algorithms with simple loops, the gap is smaller — Wasm's advantage is consistency, not always peak speed.

## 21. Startup Time and Size Optimization

Wasm's main cost is compilation — a 1MB Wasm binary takes ~50-100ms to compile on mobile. Mitigations:

- **Streaming compilation**: `WebAssembly.compileStreaming`/`instantiateStreaming` compiles while downloading — overlaps network and compile time, often 2× faster startup.
- **Code caching**: browsers cache compiled Wasm — subsequent loads skip compilation entirely (like HTTP cache but for compiled code).
- **Size optimization**: `wasm-opt` (Binaryen) strips dead code, optimizes; `wasm-snip` removes unused functions; Rust's `opt-level = "z"` or `"s"` reduces size at some performance cost.
- **Lazy compilation**: engines compile functions on first call (Liftoff baseline in V8) — startup is fast, peak performance comes later.
- **Module splitting**: large Wasm modules can be split — load core functionality first, lazy-load heavy features.

For server-side WASI, startup is faster (no browser compilation overhead) — Wasmtime compiles to native code ahead-of-time, giving near-instant startup.

## 22. Real-World Deployment Patterns

- **CDN-delivered Wasm**: Wasm binaries served from CDN edge locations — compilation happens client-side but download is fast; code caching makes repeat visits instant.
- **Edge computing**: Cloudflare Workers, Fastly Compute, Vercel Edge — Wasm modules run at edge locations for low-latency compute (image resizing, A/B testing, auth checks).
- **Plugin systems**: Wasm as a plugin format — Shopify, Figma, and others use Wasm for third-party extensions with strong sandboxing (can't crash host, can't access unauthorized resources).
- **Server-side rendering**: Wasm modules for SSR — run React/Vue components server-side via Wasm-compiled frameworks for consistent rendering.
- **Blockchain/smart contracts**: Ethereum's WebAssembly (eWasm) proposals and Polkadot's WASM runtime use Wasm for smart contract execution — sandboxed, deterministic, near-native.

The common thread: Wasm is infrastructure, not application code — it provides the execution environment (sandbox, performance, portability) while the application logic lives in the host language or the Wasm module itself — and choosing where each piece lives is an architectural decision with real performance and security consequences — and one that increasingly favors Wasm for the compute-heavy core of modern web applications and an increasingly important runtime beyond the browser.

## 23. Summary

WebAssembly brings near-native performance to the web — a binary format that compiles from C, Rust, Go, and other languages to run at 70–90% native speed in browsers. It's not a JS replacement but a complement for compute-intensive tasks. WASI extends Wasm to server-side and edge computing. Real applications (Figma, AutoCAD Web, video editors) prove Wasm's viability — the web can now run software that was previously impossible in browsers.
