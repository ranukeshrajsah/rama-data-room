---
id: comp-abstract-syntax-trees
title: "Abstract Syntax Trees: Representation, Construction, and Transformation"
domain: compilers_and_interpreters
subdomain: front_end
target_field: 10_COMPILERS_AND_INTERPRETERS
abstract: "Treatise on abstract syntax trees (ASTs): their role as the primary program representation in compilers, node types, construction from parse trees, traversal and transformation, source location tracking, and practical AST representations in modern compilers (LLVM, GCC, tree-sitter)."
keywords: [ast, syntax-tree, parse-tree, tree-traversal, source-location, tree-sitter]
agent: agent_langs_compilers
verification_status: primary_sources_reviewed
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Aho, Lam, Sethi, Ullman — Compilers: Principles, Techniques, and Tools (Ch. 3-4)"
  - "LLVM Language Reference"
  - "tree-sitter documentation"
evidence_class: widely_accepted_practice
related: [comp-parsing, comp-semantic-analysis, comp-intermediate-representations]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/10_COMPILERS_AND_INTERPRETERS/04_abstract_syntax_trees.md
document_type: document
last_reviewed: 2026-11-25
---

# Abstract Syntax Trees: Representation, Construction, and Transformation







## 1. What is an AST?

An **abstract syntax tree (AST)** is a tree representation of a program's syntactic structure, abstracting away details like parentheses and operator precedence. The AST is the compiler's primary working representation after parsing.

Example: `a + b * c` parses to:

```
    +
   / \
  a   *
     / \
    b   c
```

The AST captures structure (which operations apply to which operands) without syntactic noise.

## 2. AST vs. parse tree (CST)

- **Parse tree (concrete syntax tree, CST)**: includes all grammar symbols, including terminals and intermediate nodes. Useful for error recovery and syntax highlighting.
- **AST**: only includes meaningful nodes (expressions, statements, declarations). Used for semantic analysis and code generation.

Modern parsers often produce a **CST first**, then convert to AST. This preserves error information and enables better diagnostics.

## 3. AST node types

Typical AST nodes:

- **Literals**: `IntLiteral(42)`, `StringLiteral("hello")`.
- **Identifiers**: `Identifier(name, symbol)`.
- **Operators**: `BinaryOp(op, left, right)`, `UnaryOp(op, operand)`.
- **Expressions**: `Call(func, args)`, `MemberAccess(obj, field)`, `Index(array, index)`.
- **Statements**: `If(cond, then, else)`, `While(cond, body)`, `Return(expr)`.
- **Declarations**: `FunctionDecl(name, params, body)`, `ClassDecl(name, members)`.

Each node type has specific children and attributes.

## 4. Source location tracking

Every AST node should carry **source location information**:

- **File**: which file.
- **Line/column**: where in the file.
- **Span**: start and end positions.

This enables:

- **Error messages**: point to exact source location.
- **Debug info**: map machine code to source.
- **Refactoring**: tools like IDEs need precise locations.

## 5. AST construction

### From parse tree

The parser builds a CST, then a **tree builder** converts it to AST by:

- Discarding terminal nodes (tokens).
- Collapsing intermediate nonterminals.
- Attaching semantic information (e.g., resolving identifiers).

### Direct construction

Recursive descent parsers often build AST directly, skipping CST. This is simpler but loses some error information.

### Tree-sitter

**Tree-sitter** is a modern parser generator that produces CSTs with incremental parsing support. It's used in editors (Neovim, Atom) for syntax highlighting and code analysis.

## 6. AST traversal and transformation

ASTs are traversed for:

- **Semantic analysis**: type checking, scope resolution.
- **Optimization**: constant folding, dead code elimination.
- **Code generation**: IR generation.
- **Refactoring**: rename, extract method, inline.

### Visitor pattern

The **visitor pattern** is common for AST traversal:

```python
class Visitor:
    def visit_binary_op(self, node):
        self.visit(node.left)
        self.visit(node.right)
    def visit_identifier(self, node):
        pass
```

### Fold pattern

For functional transformations, **fold** (catamorphism) processes the tree bottom-up:

```haskell
fold :: (a -> b -> b) -> b -> Tree a -> b
```

## 7. Practical AST representations

### LLVM

LLVM uses a **typed IR** that's not a traditional AST but a graph-based representation. It's optimized for transformation and code generation.

### GCC

GCC uses **GIMPLE** (a three-address code IR) after parsing. The parser produces a tree, which is converted to GIMPLE.

### Rust

Rust's `rustc` uses a **HIR (High-Level IR)** that's a typed AST, then lowers to **MIR (Mid-Level IR)** for optimization and codegen.

### Clang

Clang uses a **C++ AST** that's a faithful representation of C/C++ syntax, then lowers to LLVM IR.

## 8. AST serialization

ASTs can be serialized for:

- **Caching**: store parsed ASTs to avoid reparsing.
- **Distributed compilation**: send ASTs to remote compilers.
- **Debugging**: dump AST for inspection.

Formats: JSON, custom binary, or language-specific (e.g., Clang's AST dump).

## 9a. AST construction techniques

### From parse tree

The parser builds a CST, then a **tree builder** converts it to AST by:

- Discarding terminal nodes (tokens).
- Collapsing intermediate nonterminals.
- Attaching semantic information (e.g., resolving identifiers).

### Direct construction

Recursive descent parsers often build AST directly, skipping CST. This is simpler but loses some error information.

### Tree-sitter

**Tree-sitter** is a modern parser generator that produces CSTs with incremental parsing support. It's used in editors (Neovim, Atom) for syntax highlighting and code analysis.

## 9b. AST traversal patterns

### Visitor pattern

The **visitor pattern** is common for AST traversal:

```python
class Visitor:
    def visit_binary_op(self, node):
        self.visit(node.left)
        self.visit(node.right)
    def visit_identifier(self, node):
        pass
```

### Fold pattern

For functional transformations, **fold** (catamorphism) processes the tree bottom-up:

```haskell
fold :: (a -> b -> b) -> b -> Tree a -> b
```

### Map pattern

**Map** (functor) transforms each node:

```haskell
map :: (a -> b) -> Tree a -> Tree b
```

## 9c. AST serialization

ASTs can be serialized for:

- **Caching**: store parsed ASTs to avoid reparsing.
- **Distributed compilation**: send ASTs to remote compilers.
- **Debugging**: dump AST for inspection.

Formats: JSON, custom binary, or language-specific (e.g., Clang's AST dump).

## 9d. AST in modern compilers

### LLVM

LLVM uses a **typed IR** that's not a traditional AST but a graph-based representation. It's optimized for transformation and code generation.

### GCC

GCC uses **GIMPLE** (a three-address code IR) after parsing. The parser produces a tree, which is converted to GIMPLE.

### Rust

Rust's `rustc` uses a **HIR (High-Level IR)** that's a typed AST, then lowers to **MIR (Mid-Level IR)** for optimization and codegen.

### Clang

Clang uses a **C++ AST** that's a faithful representation of C/C++ syntax, then lowers to LLVM IR.

## 11. Formal definition and structural properties

Formally, an AST is a **finite, labeled, ordered tree** (or DAG, when sharing is exploited) where:

- Each node has a **label** identifying its syntactic category (`BinOp`, `If`, `Decl`, ...).
- Interior nodes have ordered children matching the construct's operands/substructures.
- Leaves carry tokens or literals.

Two structural properties matter for algorithms:

- **Depth**: the longest root-to-leaf path. Expression-heavy code produces deep trees; pathological inputs (e.g., `((((((...))))))`) can produce depth O(n), which is why production parsers either enforce depth limits or use explicit stacks. Rust's parser has a recursion limit for exactly this reason.
- **Size**: number of nodes, typically O(n) in source length for a fixed grammar — but macros and templates can expand this quadratically or worse. C++ template instantiation is infamous for exponential AST/IR growth ("template metaprogramming blowup").

### AST vs. CST vs. parse tree — a precise comparison

| Feature | Parse tree (CST) | AST |
|---|---|---|
| Contains terminals (tokens) | Yes | Usually no |
| Contains unit productions | Yes | No |
| Node count | Larger (grammar-dependent) | Smaller, language-dependent |
| Preserves all source detail | Yes | No (desugared) |
| Used for | Error recovery, formatting, highlighting | Semantics, optimization, codegen |

Many modern toolchains keep **both**: a CST for fidelity and an AST for analysis. tree-sitter produces CSTs; rustc parses to AST then lowers to HIR; clang keeps a rich AST that doubles as the semantic representation.

## 12. Desugaring: from surface syntax to core AST

Parsers often produce a **surface AST** close to the grammar, then **desugar** it into a smaller **core AST**. Desugaring is a semantics-preserving transformation that moves complexity out of later phases:

- `for (i = 0; i < n; i++) body` → `i = 0; while (i < n) { body; i++; }`
- `x += e` → `x = x + e` (or kept if the language has compound-assignment semantics like overloaded `+=`)
- `a?.b` → `a == null ? null : a.b`
- List comprehensions → explicit loops (or kept as dedicated nodes)
- `async`/`await` → state-machine or coroutine desugaring (Rust's `async` lowers to generators)

Desugaring reduces the number of node types every later phase must handle — a form of **front-end factoring**. The danger is losing source locations: every desugared node must inherit spans from the original construct so error messages still point at user code, not compiler-generated scaffolding.

## 13. Free and bound variables on trees

Semantic analysis needs to distinguish **bound** occurrences (declarations, binders) from **free** occurrences (uses). On an AST, this is computed by two traversals:

- **Bound-variable analysis**: walk the tree carrying a set of in-scope names; a `Decl`/`Param` node adds its name; an `Ident` occurrence is bound if its name is in scope.
- **Free-variable computation**: the free variables of a subtree are its uses minus names bound within it — essential for closure conversion and lambda lifting in functional-language compilers.

Example: in `λx. λy. x + y`, `x` is bound by the outer lambda, `y` by the inner; the free variables of the body `x + y` are `{x, y}` relative to the inner lambda alone but `{}` relative to the whole term. Getting this right is what makes alpha-renaming (`λx.λy.x+y` ≡ `λa.λb.a+b`) and capture-avoiding substitution possible — standard material from *Types and Programming Languages* (Pierce).

## 14. CST→AST lowering: a concrete algorithm

When a parser produces a CST, lowering to AST is a bottom-up tree rewrite:

```
lower(node):
    if node is terminal: return drop            # discard tokens
    children' = [lower(c) for c in node.children if c not terminal]
    match node.label:
        "expr" → collapse single-child chains (unit productions)
        "add_expr" → BinOp('+', children'[0], children'[1])
        "if_stmt" → If(children'[0], children'[1], children'[2])
        ...
    attach: kind, span, resolved-name slot (filled later by Sema)
```

Practical optimizations:

- **Chain collapsing**: `expr → term → factor → id` collapses to `Ident` — the AST skips single-child nonterminals entirely.
- **Syntactic predicates**: parenthesization is *not* preserved in the AST (it only affected parse shape); `(a+b)*c` and `a+b*c` produce different trees naturally because the AST encodes structure, not surface spelling.
- **Error nodes**: terminals that failed to parse become `Error` nodes carrying diagnostics — this is how rustc and clang continue after syntax errors.

## 15. AST annotations and attributed trees

The AST is progressively **annotated** as later phases run:

- **Sema** adds: resolved symbol references, types, constant values, purity/constness, effect info.
- **Lowering** adds: desugared form pointers, coroutine state info, drop flags.
- **Optimization** (in tree-based compilers) adds: rewritten nodes, folded constants.

An **attributed AST** is one where each node carries semantic attributes — the formal basis of **attribute grammars** (covered in the semantic-analysis treatise). In implementation terms, this is usually a side-table (`node_id → attributes`) rather than mutating nodes, which keeps the AST immutable for incremental recomputation — the approach rust-analyzer uses to re-typecheck only edited functions.

## 16. Serialization and persistence of trees

ASTs are serialized for:

- **Build caching**: Clang's modules and Rust's incremental cache serialize HIR/MIR; a warm build can skip parsing entirely.
- **Distributed compilation**: "cloud build" systems ship ASTs (or IR) to remote workers — Facebook's bvcc and distributed build systems do this at IR level.
- **Debug dumps**: `clang -Xclang -ast-dump`, `rustc -Zunpretty=hir-tree` produce human-readable tree dumps — indispensable for compiler debugging.
- **Language servers**: the AST (or a lossless CST) underlies every IDE feature; it must be cheap to keep in memory and update incrementally.

Format considerations: ASTs are pointer-heavy graphs; naive serialization is slow. Production systems use flat arrays of nodes with integer child indices (arena allocation), which serializes compactly and improves cache locality during traversal — a technique used in rustc's `hir` and in tree-sitter's `Subtree` representation.

## 17. Traversal machinery beyond visitors

The visitor pattern is one option; production compilers use several:

- **Cursor-based traversal** (clang's `RecursiveASTVisitor`, `StmtVisitor`): visitors can skip subtrees, track state, and — critically — recurse into template instantiations on demand.
- **Fold/catamorphism**: bottom-up evaluation returning a value per node — natural for type checking and constant evaluation.
- **Zippers**: functional trees support O(1) local edits and navigation via a "focus" path — useful for IDE refactorings.
- **Streaming/traversal-with-early-exit**: name lookup, definite-assignment checks, and lint passes often need only "find first violation" — a callback that can abort traversal early.

Choosing the right traversal matters: a visitor that allocates per node will be 10× slower than one using an arena and integer indices. Compiler performance work is often traversal performance work.

## 18. ASTs in interpreters and dynamic languages

ASTs aren't only for compiled languages. Interpreters walk ASTs directly:

- **Tree-walking interpreters** (early Python, many teaching languages) evaluate the AST recursively per execution — simple but slow because the tree is re-traversed every time.
- **Bytecode-compiling interpreters** (CPython, Lua, JavaScriptCore's early Ignition) compile the AST to a flat bytecode once, then interpret that — faster per-execution and enables optimizations like constant folding at "compile" time.
- **JIT hybrid**: the AST/bytecode serves as the source of truth; profiling data guides tier-up to optimized machine code.

The AST remains valuable even when a bytecode exists: CPython keeps `co_consts` and the code object's structure inspectable via `dis`, and debugging tools can map bytecode offsets back to AST nodes. This dual representation — rich tree for tooling, flat bytecode for execution — is the dominant architecture for dynamic languages.

## 19. ASTs and macros

Macro systems stress AST design:

- **Hygienic macros** (Scheme `syntax-rules`, Rust `macro_rules!`) manipulate syntax objects that carry **marks** (sets of renamings) ensuring introduced identifiers don't capture user bindings. The AST must therefore support nodes that are simultaneously syntax (for pretty-printing) and semantics (for hygiene).
- **Procedural macros** (Rust `proc_macro`, C++ templates-as-metaprogramming) receive token trees or ASTs and emit new ones — they run at compile time and can inspect spans for error reporting.
- **Template instantiation** (C++, generics): conceptually expands the AST per instantiation; compilers must decide whether to instantiate eagerly (C++), lazily per-use (Rust monomorphization at codegen), or share representations (Java erasure, .NET generics share code with type handles).

The design lesson: an AST that must support macros needs to preserve enough surface information (spans, hygiene marks, token identity) that pure "semantic" trees lose. This is why rustc keeps `ast`, `hir`, and token streams as *separate* representations rather than collapsing them.

## 20. AST size, memory, and engineering trade-offs

For a production compiler, AST memory layout is a first-order concern:

- **Node representation**: tagged unions (C++ `std::variant`-style) vs. virtual dispatch (slow) vs. integer-kind + arena-allocated payload (fast, cache-friendly). rustc uses a `Node` enum with kind tags; clang uses class hierarchies with virtual `getStmtClass()`.
- **Child storage**: vectors of pointers (flexible) vs. flat arrays of child indices (compact, cache-friendly) vs. fixed-size arrays for known arities.
- **Sharing**: common subexpressions can be shared (DAG) — dangerous for mutation, great for memory; most ASTs stay trees to keep parent pointers and spans simple.
- **Arena allocation**: all nodes allocated from a bump arena — O(1) allocation, no per-node free, whole-tree teardown in O(1). Used by clang (`ASTContext`), rustc, and most serious compilers.

A 100k-line C++ file can produce an AST of tens of millions of nodes; at ~32–64 bytes/node that's gigabytes — which is why clang has `-fsyntax-only` fast paths, why rustc streams some analyses, and why IDE-focused parsers like tree-sitter deliberately keep trees smaller (CSTs without semantic annotation).

## 21. ASTs for error recovery and partial programs

A subtle but crucial property: production ASTs must represent **invalid programs** well enough for tooling. rustc's parser produces ASTs even when name resolution or type checking later fails; clang builds an AST for `int x = ;` containing an error-expression node. Design requirements:

- **Error nodes**: dedicated node kinds (`ErrorExpr`, `RecoveryExpr`) carrying diagnostics, so later phases skip them rather than crash.
- **Missing nodes**: optional children (`Option<Box<Expr>>`) for absent optional clauses (e.g., `else` branch) — distinguishable from present-but-wrong nodes.
- **Speculative parsing**: clang's `Sema::ActOnCXXTryBlock` etc. parse ambiguous constructs speculatively, then commit or discard — the AST is built tentatively and rolled back on failure.
- **Partial ASTs for IDEs**: as the user types, the file is often syntactically incomplete; the parser must produce a *best-effort* tree (tree-sitter's ERROR nodes, rust-analyzer's fault-tolerant parser) so completions and highlighting still work.

This requirement pushes AST design toward **total functions**: `parse : String → AST` should return *something* for every input, with errors encoded in the tree rather than exceptions. Totality is what separates IDE-grade parsers from compiler-grade ones — and increasingly, production compilers adopt it too.

A related concern is **round-tripping**: can the AST be printed back to source faithfully? Formatters (clang-format, rustfmt, prettier) solve this by working on the CST or token stream rather than the AST, since the AST discards comments' exact placement and parentheses. The AST answers "what does the program mean"; the CST/token stream answers "how was it written." Keeping both representations — linked by spans — is the architecture used by essentially every serious toolchain today. In short: the AST is the compiler's truth about meaning; the CST and token stream are the user's truth about spelling; source spans are the bridge that lets diagnostics, refactorings, and formatters move between the two worlds without losing precision.

## 22. Exercises and further reading

1. Draw the CST and AST for `if (x > 0) { y = x * 2; } else y = 0;` in a C-like grammar. Identify which CST nodes disappear in the AST.
2. Implement desugaring for `for` loops and `+=` in a small AST→AST rewriter; verify spans are preserved.
3. Compute free variables of `λx. (λy. x + y) z` step by step; identify which occurrences are bound where.
4. Explain why `(a + b) * c` and `a + (b * c)` produce different ASTs but identical CSTs only if the grammar is ambiguous — when can a CST *fail* to disambiguate?
5. Further reading: Aho et al. Ch. 3–4; *Engineering a Compiler* (Cooper & Torczon); the rustc dev guide chapters on HIR, MIR, AST lowering, and incremental compilation; the tree-sitter documentation on incremental parsing, CST fidelity, and error recovery.

## 23. Summary

ASTs are the compiler's primary working representation, capturing program structure without syntactic noise. Understanding AST construction, traversal, and transformation is essential for compiler implementers and tool developers.
