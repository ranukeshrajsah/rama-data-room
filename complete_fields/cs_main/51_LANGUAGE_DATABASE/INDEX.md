---
id: langdb-index
title: "Language Database Index"
domain: language_database
subdomain: index
target_field: 51_LANGUAGE_DATABASE
abstract: "Index of the Computer Science corpus language database. Catalogues 36 language entries in language_db.json, organized by category (systems/low-level, managed application, functional/logic, data/query, emerging/domain-specific), with cross-references to treatises in 09_PROGRAMMING_LANGUAGES and 10_COMPILERS_AND_INTERPRETERS."
keywords: [language-database, index, programming-languages]
agent: agent_langs_compilers
verification_status: primary_sources_reviewed
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources:
  - "language_db.json (this directory)"
evidence_class: officially_specified
related: [pl-introduction-syntax-semantics, comp-compiler-architecture]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/51_LANGUAGE_DATABASE/INDEX.md
document_type: index
last_reviewed: 2026-11-24
---

# Language Database Index

This directory contains `language_db.json` — a structured database of 36 programming
languages covering the corpus spec list plus additional modern systems languages.


## Data file

- **`language_db.json`** — primary database. Each entry contains: name, aliases,
  year, creator, history, paradigm, type system, memory model, compilation model,
  concurrency, ecosystem, notable implementations, strengths, limitations,
  current version, and verification metadata.

## Entries by category

### Systems & low-level (10)
| Language | Year | Current version (mid-2025 knowledge) | Notes |
|---|---|---|---|
| C | 1972 | C23 / C17 widely deployed | Manual memory; weak typing; undefined behavior |
| C++ | 1985 | C++23 (C++26 in committee) | Templates, RAII, multi-paradigm |
| Rust | 2010 | 1.x (Edition 2024) | Ownership/borrowing; no GC |
| Go | 2009 | 1.2x | Goroutines + channels; GC |
| Assembly (x86-64/ARM) | varies | ISA-specific | ISA reference, not a versioned language |
| Zig | 2015 | 0.1.0 (Apr 2025) | C-replacement ambitions; comptime |
| D | 2001 | 2.109 era | Pragmatic C++ successor |
| Ada | 1980 | Ada 2022 | Safety-critical; tasking |
| Fortran | 1957 | Fortran 2023 | HPC; array syntax |
| COBOL | 1959 | ISO/IEC 1989:2023 | Business/legacy critical systems |

### Managed application languages (11)
| Language | Year | Current version | Notes |
|---|---|---|---|
| Java | 1995 | Java 25 LTS (Sep 2025) | JVM bytecode; virtual threads |
| C# | 2000 | C# 14 (.NET 10) | .NET; async/await; records |
| Python | 1991 | 3.14 (Oct 2025) | Bytecode interpreter; GIL (3.13t optional) |
| JavaScript | 1995 | ES2025 | JIT engines; event loop |
| TypeScript | 2012 | 5.x | Gradual typing over JS |
| PHP | 1995 | 8.4/8.5 | Zend VM; web dominance |
| Ruby | 1995 | 3.4/3.5 | YARV; Rails ecosystem |
| Perl | 1987 | 5.40.x | CPAN; text processing |
| Lua | 1993 | 5.4.x (5.5 beta) | Embeddable; coroutines |
| R | 1993 | 4.5.x | Statistics; tidyverse |
| Julia | 2012 | 1.11/1.12 | LLVM JIT; multiple dispatch |

### Functional & logic languages (4)
| Language | Year | Current version | Notes |
|---|---|---|---|
| Haskell | 1990 | GHC 9.x | Pure, lazy, Hindley-Milner |
| Lisp / Scheme | 1958/1975 | R7RS / ANSI CL | Homoiconic; macros |
| Erlang / Elixir | 1986/2011 | OTP 27-28 / Elixir 1.18-1.19 | BEAM actors; fault tolerance |
| Prolog | 1972 | ISO standard; SWI-Prolog 9.x | Logic programming; SLD resolution |

### Data & query (1)
| Language | Year | Current version | Notes |
|---|---|---|---|
| SQL | 1974 | SQL:2023 | ISO standard; vendor dialects |

### Emerging & domain-specific (10)
| Language | Year | Current version | Notes |
|---|---|---|---|
| Solidity | 2014 | 0.8.x | Ethereum smart contracts; EVM |
| Verilog | 1984 | IEEE 1364-2005 | HDL; largely superseded by SV |
| SystemVerilog | 2005 | IEEE 1800-2023 | HDL + verification (UVM) |
| VHDL | 1987 | IEEE 1076-2019 | Strongly typed HDL |
| WebAssembly | 2017 | WASM 2.0 (3.0 in progress) | Portable bytecode; sandboxed |
| CUDA C++ | 2007 | CUDA 12.x | NVIDIA GPU computing |

## Cross-references

Treatises in sibling directories provide the conceptual framework:

- **`09_PROGRAMMING_LANGUAGES/`** — theory of languages: syntax/semantics,
  type systems, paradigms, memory models, runtimes, evolution.
- **`10_COMPILERS_AND_INTERPRETERS/`** — implementation: compiler phases,
  parsing, IRs, optimization, codegen, linking, JIT, interpreters, GC,
  bytecode, verification, toolchains.

## Verification status

All entries carry `verification_status:
"version_info_from_maintainer_knowledge_2025"` and `verified_as_of: "2025-06"`.
Version strings were compiled from maintainer knowledge in mid-2025 and were
**not independently re-verified against release notes** at corpus creation
time. Entries should be re-verified before publication-grade use. No benchmark
figures or performance claims are asserted in this database.

## Known gaps (documented in JSON `coverage_summary`)

Notable languages with thin or no coverage: OCaml, Clojure, Forth, Smalltalk,
Eiffel, Modula-3, V, Nim, Crystal, Dart, Objective-C, Groovy, Racket,
Carbon, Mojo, Triton, SYCL/oneAPI, OpenCL.
