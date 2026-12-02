---
id: comp-linking-loading
title: "Linking and Loading: From Object Files to Executables"
domain: compilers_and_interpreters
subdomain: toolchain
target_field: 10_COMPILERS_AND_INTERPRETERS
abstract: "Treatise on linking and loading: object file formats, symbol resolution, static vs. dynamic linking, relocations, shared libraries, executables, and the role of linkers (ld, gold, lld) and loaders. Covers ELF, Mach-O, and PE formats."
keywords: [linking, loading, object-file, elf, shared-library, dynamic-linking, static-linking, ld]
agent: agent_langs_compilers
verification_status: officially_specified
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "System V ABI"
  - "ELF Specification"
  - "ld documentation"
evidence_class: officially_specified
related: [comp-code-generation, comp-toolchains, pl-runtime-systems]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/10_COMPILERS_AND_INTERPRETERS/09_linking_and_loading.md
document_type: document
last_reviewed: 2026-11-25
---

# Linking and Loading: From Object Files to Executables

## 1. The linking problem

Compilers produce **object files** containing code and data with **undefined symbols** — references to functions and variables defined elsewhere. The **linker** resolves these symbols and produces an executable or shared library.

## 2. Object file formats

### ELF (Executable and Linkable Format)

ELF is the standard format on Linux and most Unix systems:

- **Header**: identifies file type (executable, shared object, relocatable).
- **Sections**: `.text` (code), `.data` (initialized data), `.bss` (uninitialized data), `.rodata` (read-only data).
- **Symbols**: global and local symbols, symbol tables.
- **Relocations**: fix-up information for addresses.

### Mach-O

Mach-O is the format on macOS/iOS:

- **Header**: magic number, CPU type, file type.
- **Load commands**: specify segments, sections, symbols.
- **Segments**: `__TEXT`, `__DATA`, `__LINKEDIT`.

### PE (Portable Executable)

PE is the format on Windows:

- **DOS header**: legacy compatibility.
- **PE header**: COFF header, optional header.
- **Sections**: `.text`, `.data`, `.rdata`, `.reloc`.

## 3. Static vs. dynamic linking

### Static linking

**Static linking** copies all needed object code into the executable at link time:

- **Pros**: self-contained executable, no runtime dependencies.
- **Cons**: larger binaries, no sharing, updates require relinking.

Example: `gcc -static` on Linux produces a statically linked executable.

### Dynamic linking

**Dynamic linking** links against shared libraries at runtime:

- **Shared libraries**: `.so` (Linux), `.dylib` (macOS), `.dll` (Windows).
- **Dynamic linker**: loads shared libraries, resolves symbols at runtime.
- **PLT/GOT**: Procedure Linkage Table and Global Offset Table for indirect calls.

**Pros**: smaller binaries, shared libraries, easier updates.
**Cons**: runtime overhead, dependency management.

## 4. Relocations

**Relocations** are fix-ups applied by the linker to resolve addresses:

- **Absolute relocations**: replace placeholder with final address.
- **Relative relocations**: adjust by offset (e.g., PC-relative addressing).
- **Section relocations**: reference symbols in other sections.

Example: a call to `printf` might be relocated to the actual address of `printf` in `libc.so`.

## 5. Symbol resolution

The linker resolves **undefined symbols** by searching:

1. **Object files** provided on command line.
2. **Libraries** (`-l` flag or explicit paths).
3. **Standard libraries** (libc, libm, etc.).

**Symbol visibility**:

- **Global symbols**: visible to other object files.
- **Local symbols**: visible only within the object file.
- **Weak symbols**: can be overridden (e.g., `malloc` hooks).

## 6. Shared libraries

### Creating shared libraries

- **Linux**: `gcc -shared -fPIC -o libfoo.so foo.o`
- **macOS**: `clang -dynamiclib -o libfoo.dylib foo.o`
- **Windows**: `cl /LD foo.c /link /OUT:foo.dll`

### Position-independent code (PIC)

**PIC** allows shared libraries to be loaded at any address. It uses:

- **GOT (Global Offset Table)**: table of addresses for external symbols.
- **PLT (Procedure Linkage Table)**: stubs for function calls.

### Dynamic linking process

1. **Loader**: loads executable and shared libraries.
2. **Dynamic linker**: resolves symbols, applies relocations.
3. **Lazy binding**: resolve symbols on first use (PLT).
4. **Relocation**: apply address fix-ups.

## 7. Practical linkers

- **ld**: GNU linker, traditional Unix linker.
- **gold**: faster GNU linker, better for large projects.
- **lld**: LLVM linker, fast and modular.
- **link.exe**: Microsoft linker for Windows.
- **dyld**: macOS dynamic linker.

## 8a. Object file format details

### ELF structure

ELF files have a header followed by sections:

```
ELF Header
Section Headers
Program Headers (for executables/shared objects)
Sections:
  .text      — code
  .data      — initialized data
  .bss       — uninitialized data (no file space)
  .rodata    — read-only data
  .symtab    — symbol table
  .strtab    — string table
  .rela.*    — relocation sections
  .debug_*   — debug info
```

### Symbol table

The symbol table maps names to addresses:

- **Global symbols**: visible to other object files.
- **Local symbols**: visible only within the object file.
- **Weak symbols**: can be overridden.
- **Undefined symbols**: references to external definitions.

### Relocation types

Common relocation types:

- **R_X86_64_32**: absolute 32-bit address.
- **R_X86_64_PC32**: PC-relative 32-bit offset.
- **R_X86_64_GOTPCREL**: GOT-relative for PIC.
- **R_X86_64_PLT32**: PLT-relative for function calls.

## 8b. Dynamic linking in depth

### Shared library loading

1. **Loader**: reads executable, loads shared libraries.
2. **Dynamic linker**: resolves symbols, applies relocations.
3. **Lazy binding**: resolve symbols on first use (PLT).
4. **Relocation**: apply address fix-ups.

### PLT/GOT mechanism

```
call printf@plt    ; call PLT stub
PLT stub:          ; jump to GOT entry
GOT entry:         ; initially points to resolver
resolver:          ; resolve symbol, update GOT
printf:            ; actual function
```

After first call, GOT entry points directly to `printf` — subsequent calls are fast.

### Position-independent code (PIC)

PIC allows shared libraries to be loaded at any address:

- **GOT (Global Offset Table)**: table of addresses for external symbols.
- **PLT (Procedure Linkage Table)**: stubs for function calls.
- **PC-relative addressing**: access local data relative to instruction pointer.

## 8c. Static vs dynamic linking trade-offs

| Aspect | Static | Dynamic |
|---|---|---|
| Binary size | Large | Small |
| Startup time | Fast | Slower (dynamic linking) |
| Memory usage | High (no sharing) | Low (shared libraries) |
| Updates | Recompile/relink | Update .so file |
| Portability | High (self-contained) | Depends on runtime |
| Security | Easier to audit | More complex (LD_PRELOAD) |

## 8d. Linker optimizations

Modern linkers perform optimizations:

- **Dead code elimination**: remove unused functions.
- **Section GC**: remove unused sections (`-ffunction-sections -Wl,--gc-sections`).
- **Link-time optimization (LTO)**: optimize across object files.
- **Incremental linking**: reuse previous link results.
- **Parallel linking**: use multiple threads.

## 8e. Debugging and profiling tools

- **nm**: list symbols in object files.
- **objdump**: disassemble object files.
- **readelf**: examine ELF headers.
- **ldd**: list shared library dependencies.
- **strace**: trace system calls.
- **ltrace**: trace library calls.

## 9. A worked linking session

Consider three translation units:

```c
/* util.c */
int add(int a, int b) { return a + b; }
```

```c
/* main.c */
extern int add(int, int);
extern int global_flag;
int main(void) {
    return add(1, 2) + global_flag;
}
```

```c
/* data.c */
int global_flag = 7;
```

### Step 1: compilation to relocatable objects

```
$ gcc -c util.c -o util.o
$ gcc -c main.c -o main.o
$ gcc -c data.c -o data.o
```

Each `.o` is a relocatable ELF file. `main.o`'s `.text` contains the code for `main`, but the call to `add` and the load of `global_flag` are placeholders: the relocation section `.rela.text` records entries like:

```
Offset  Type            Sym. Name      Addend
0x14    R_X86_64_PLT32  add            -4
0x22    R_X86_64_PC32   global_flag    -4
```

The `-4` addend compensates for the PC-relative displacement being measured from the *end* of the instruction on x86-64.

### Step 2: static linking

```
$ gcc -o prog main.o util.o data.o
```

The linker performs these passes:

1. **Symbol table construction.** All three symbol tables are merged into one global table: `add`, `main`, `global_flag` are defined; `main`'s undefined references to `add` and `global_flag` are noted.
2. **Section placement.** All `.text` sections are concatenated into one output `.text`; likewise `.data`, `.rodata`, `.bss`.
3. **Address assignment.** The linker chooses base addresses for the output sections (for a non-PIE executable, typically `0x400000` for `.text`).
4. **Relocation application.** For each relocation entry, the linker computes the final value. For `R_X86_64_PLT32` referencing `add` in a static link, the target is the resolved address of `add` in the merged `.text`; the addend is applied and the 32-bit PC-relative displacement is written into the instruction.
5. **Entry point.** `main` is recorded in `e_entry` via the C runtime's `_start` (from `crt1.o`/`crt0.o`, which the compiler driver adds automatically).

### Step 3: inspecting the result

```
$ readelf -h prog        # ELF header: type EXEC, machine x86-64
$ readelf -s prog        # symbol table
$ objdump -d prog        # disassembly
$ ldd prog               # dynamic dependencies
```

For a dynamically linked `prog`, `ldd` shows `linux-vdso`, `libc.so.6`, and `ld-linux-x86-64.so.2` (the dynamic loader itself, which is also the dynamic linker).

## 10. Symbol resolution rules in detail

The linker resolves symbol references left-to-right through its input list, with an important subtlety: **when a library is encountered, only the object files inside it that satisfy currently-undefined symbols are extracted.** This is why link order matters.

### The classic link-order bug

```
$ gcc main.o -lfoo -lbar     # wrong order → undefined reference
$ gcc main.o -lbar -lfoo     # correct order
```

If `libfoo.a` contains `foo()` which calls `bar()` defined in `libbar.a`, then `-lfoo` must precede `-lbar`: when the linker processes `-lfoo` it extracts `foo.o`, creating a new undefined reference to `bar`; only then does it scan `-lbar` and find `bar`. Putting `-lbar` first means the archive is scanned while nothing references `bar`, so nothing is extracted — and the later undefined `bar` can never be satisfied (archives are not rescanned unless wrapped in `--start-group`/`--end-group` or repeated).

### Symbol interposition and the linker's perspective

In dynamic linking, the *first* definition in breadth-first search order wins. The runtime linker (`ld.so`/`dyld`) builds a global scope by searching the executable, then its `DT_NEEDED` libraries in order, then transitive dependencies. A symbol defined in the executable overrides one in `libc.so` — this is the mechanism behind `LD_PRELOAD`, malloc interposers, and how test harnesses stub library calls. The static linker merely records the executable's own definitions and leaves inter-library resolution to runtime.

### Weak symbols and common symbols

- **Weak symbols** (`__attribute__((weak))`, `.weak` in assembly) resolve only if no strong definition exists; they are the mechanism behind overridable `malloc`, default `__gmon_start__`, and weak vtables in C++.
- **Common symbols** (uninitialized tentative definitions like `int x;` in multiple translation units under `-fcommon`) are merged by the linker into a single definition. GCC ≥10 defaults to `-fno-common`, which instead emits a strong symbol per TU and *fails* on duplicates — historically this caused subtle duplicate-definition bugs in old codebases.

## 11. Relocations, worked

Take a tiny object:

```asm
; add.c compiled for x86-64
.globl add
add:
    lea (%rdi,%rsi), %eax
    ret
.globl helper
helper:
    call add            ; placeholder: 0x00000000 (E8 00 00 00 00)
    ret
```

The call instruction encodes a 32-bit PC-relative displacement: `target = next_insn + disp32`. After linking, suppose `add` lands at `0x401120` and the `call`'s next instruction is at `0x4010f8`. Then `disp32 = 0x401120 - 0x4010f8 = 0x28`, and the linker patches the four bytes following `E8` with `28 00 00 00`. This is exactly what `R_X86_64_PC32`/`R_X86_64_PLT32` compute; the addend accounts for `next_insn` vs. instruction start.

**Copy relocations** handle a subtle case: when non-PIC code in an executable references a *data* symbol that actually lives in a shared library, the linker cannot know the library's load address at static-link time. The solution is for the dynamic linker to allocate space for the symbol in the executable's `.bss` at runtime, copy the initial value from the library, and redirect all references to the executable's copy — ensuring a single canonical address for the variable across the process.

**TEXTREL** is the relocation analog for *code*: if an object needs absolute relocations in `.text`, the dynamic linker must make the text pages writable briefly (or permanently), defeating W^X protections. Modern toolchains refuse or warn (`DT_TEXTREL`); `-z text` makes it a hard error. This is why `-fPIC` matters for shared libraries.

## 12. Linker scripts and memory layout

The linker script (default scripts viewable via `ld --verbose`) controls output section placement, symbol definitions, and entry point. A minimal custom script can:

- Place `.text` at a fixed address (bare-metal/embedded).
- Define symbols like `_stack_top`, `_etext` consumed by assembly/runtime code.
- Garbage-collect unused sections in a custom order.
- Merge `.rodata` from all objects into a read-only segment mapped with specific permissions.

Key directives: `SECTIONS { ... }`, `PHDRS { ... }`, `ENTRY(symbol)`, `INSERT BEFORE/AFTER`, `KEEP()`. On bare-metal targets (no OS loader), the linker script *is* the memory map — it decides where flash, RAM, and vector tables live.

## 13. Loader responsibilities (runtime)

The **loader** (`execve` → `ld.so` on Linux, `dyld` on macOS, `ntdll`/loader on Windows) does more than the static linker did:

1. **Map segments**: reads program headers, `mmap`s each PT_LOAD segment at its chosen base.
2. **Map dependencies**: recursively loads `DT_NEEDED` libraries, respecting `DT_RPATH`/`DT_RUNPATH`, `LD_LIBRARY_PATH`, `/etc/ld.so.cache`, and default paths.
3. **Relocate**: applies dynamic relocations (`.rela.dyn`, `.rela.plt`), writes GOT entries, resolves data symbols (including copy relocations).
4. **Bind lazily or eagerly**: lazy binding resolves PLT entries on first call via `_dl_runtime_resolve`; `-Wl,-z,now`/`BIND_NOW` resolves everything at load (required for full RELRO hardening).
5. **Run initializers**: calls ELF constructors (`DT_INIT`/`DT_INIT_ARRAY`), then jumps to `_start`.

### Security-relevant linker/loader features

- **RELRO** (`-Wl,-z,relro`): makes GOT read-only after relocation; `-z now` completes it (Full RELRO), blocking GOT-overwrite attacks.
- **PIE/PIC** (`-pie`, `-fPIE`): loads the executable at a random base, defeating fixed-address exploits; modern distros default to PIE.
- **`LD_PRELOAD`/`DYLD_INSERT_LIBRARIES`**: powerful debugging/interposition features that are also attack surface — setuid binaries sanitize the environment.

## 14. Archives, symbol visibility, and linker edge cases

### Static libraries (`.a`)

A static library is an `ar` archive — literally a header plus concatenated `.o` files, plus a symbol index produced by `ranlib` (or `ar s`). The linker scans the index to decide which members to extract. Because extraction is demand-driven, a library member that is never referenced costs nothing — which is why dead code in static libraries doesn't bloat binaries (unlike dead code in a linked `.o` passed directly on the command line, which is always included).

Two consequences worth remembering:

- **Order matters** as shown earlier; circular dependencies between two archives require `--start-group libA.a libB.a --end-group` so the linker rescans until fixpoint.
- **Whole-archive linking** (`-Wl,--whole-archive libfoo.a -Wl,--no-whole-archive`) forces every member in — used when registration patterns rely on static initializers (e.g., plugin registries) that nothing explicitly references.

### Visibility and export control

- **ELF symbol visibility** (`__attribute__((visibility("hidden")))`, `-fvisibility=hidden`): hidden symbols are not exported from shared libraries — smaller dynamic symbol tables, faster lookup, and prevention of accidental interposition. This is why libraries compile with `-fvisibility=hidden` + explicit `__attribute__((visibility("default")))` on the public API.
- **Version scripts** (`libfoo.map`): assign symbol version nodes (`VER_1.0`, `VER_2.0`) so a library can evolve its ABI — old clients keep resolving to old symbols while new clients get new ones. `ld --version-script` implements this; glibc and most system libraries rely on it.
- **`--exclude-libs`**: hide symbols from *static* archives embedded in shared objects, a lighter-weight alternative.

### Constructor/destructor ordering

ELF supports `DT_INIT`/`DT_INIT_ARRAY` and `DT_FINI`/`DT_FINI_ARRAY`. Ordering rules: dependencies initialize before dependents (a library's init runs before the executable's), and within a module, init functions run in array order while fini functions run in *reverse* order. C++ static initializers become init-array entries; this is why global-object construction order across translation units is formally unspecified — the classic "static initialization order fiasco."

### `dlopen` and runtime linking

`dlopen`/`dlsym` load shared libraries at *runtime*, after process start. Uses: plugins, `LD_PRELOAD`-style interposition, JIT runtimes loading helper libraries, and `dlmopen` namespaces (isolated symbol scopes). The same relocation machinery applies, but symbol resolution happens lazily at first `dlsym` in some configurations (`RTLD_LAZY` vs `RTLD_NOW`).

## 14a. Common linker errors and diagnostics

Recognizing linker diagnostics saves hours:

- **`undefined reference to 'foo'`**: almost always link order (archive scanned before the reference exists) or a missing `-l`/object. Check with `nm -u main.o` which symbols remain undefined.
- **`multiple definition of 'x'`**: two strong definitions — classic `-fcommon` vs `-fno-common` issue, or a header defining a non-`inline` global.
- **`relocation truncated to fit: R_X86_64_PC32`**: a 32-bit PC-relative relocation can't reach its target — typically linking non-PIC objects into a PIE executable at extreme distances, or a missing `-fPIC` when building shared libraries.
- **`cannot find -lfoo`**: the library isn't in the linker search path; use `-L/path` or check `gcc -print-search-dirs`.
- **`undefined symbol: __gxx_personality_v0`**: C++ objects linked without the C++ runtime — link with `g++`/`clang++`, not `gcc`.
- **`FILE format not recognized`**: architecture or format mismatch (e.g., passing a `.o` built for ARM to an x86 linker, or a Mach-O object to `ld`).

`ldd`/`otool -L` show runtime deps; `readelf -d` shows `NEEDED` entries; `LD_DEBUG=libs,symbols` makes the dynamic linker narrate its resolution process — invaluable when a symbol resolves to the "wrong" library.

## 14b. Historical notes on linking

Linking predates compilers: 1950s assemblers already produced relocatable object modules that a separate "loader" combined — the term "linker" comes from literally *linking* modules' address references. Early systems used absolute linking (fixed load addresses); the shift to relocatable linking in the 1960s enabled multiprogramming. Dynamic linking emerged with Multics and matured with Unix shared libraries in the 1980s–90s; macOS's two-level namespace (dyld) and ELF's global scope are the two surviving designs. Windows' PE format retains COFF-era structures (the DOS stub still exists for nostalgia/compatibility). Understanding this history explains otherwise odd constraints: e.g., why ELF has both `DT_NEEDED` and `DT_RUNPATH`, or why Windows DLLs default to eager binding semantics different from ELF's lazy PLT.

## 15. Exercises

1. Compile the three-file example statically and dynamically; use `readelf -r` to compare relocation records before and after linking.
2. Reproduce the link-order failure: put `-lfoo` after `main.o` in the wrong order and observe the undefined reference; fix with `--start-group`.
3. Write a two-TU program where a global `int` is defined in two files; compile with `-fcommon` vs `-fno-common` and explain the difference.
4. Disassemble a call through `printf@plt` before and after the first invocation; identify the GOT entry transition.
5. Build a shared library without `-fPIC` and observe `TEXTREL` warnings with `readelf -d`/`-l`.

## 16. Further reading

- *Linkers and Loaders* — John R. Levine (Morgan Kaufmann, 1999): the classic treatment; ELF internals, archive format, symbol resolution.
- *System V ABI* and the *ELF Specification* (toolset docs): authoritative format definitions.
- *Oracle Solaris Linker and Libraries Guide*: excellent PLT/GOT and dynamic-linking walkthrough, applicable beyond Solaris.
- Ulrich Drepper's *"How to Write Shared Libraries"* (2006): still the best practical guide to PIC/PLT/GOT and symbol interposition.
- `man ld`, `man dlopen`, `man 7 ld.so` for platform specifics.

## 17. Summary

Linking and loading are the final stages of compilation, producing executables from object files. Understanding object formats, symbol resolution, static vs. dynamic linking, and relocations is essential for systems programmers and tool developers.
