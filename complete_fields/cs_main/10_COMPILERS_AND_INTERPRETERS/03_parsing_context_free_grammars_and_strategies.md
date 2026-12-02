---
id: comp-parsing-context-free
title: "Parsing and Context-Free Grammars: LL, LR, and Practical Parsing Strategies"
domain: compilers_and_interpreters
subdomain: front_end
target_field: 10_COMPILERS_AND_INTERPRETERS
abstract: "Comprehensive treatise on parsing context-free grammars: top-down (LL, recursive descent) vs. bottom-up (LR, LALR) strategies, parsing tables, grammar ambiguity, error recovery, and practical parsing tools (bison, yacc, ANTLR, PEG). Discusses the trade-offs between expressiveness and implementation complexity."
keywords: [parsing, ll, lr, lalr, context-free-grammar, recursive-descent, bison, antlr, peg]
agent: agent_langs_compilers
verification_status: primary_sources_reviewed
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Aho, Lam, Sethi, Ullman — Compilers: Principles, Techniques, and Tools (Ch. 4-5)"
  - "bison manual"
  - "ANTLR documentation"
evidence_class: mathematically_proven
related: [comp-lexical-analysis, comp-abstract-syntax-trees, comp-semantic-analysis]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/10_COMPILERS_AND_INTERPRETERS/03_parsing_context_free_grammars_and_strategies.md
document_type: document
last_reviewed: 2026-11-25
---

# Parsing and Context-Free Grammars: LL, LR, and Practical Parsing Strategies

## 1. The parsing problem

Parsing converts a token stream into a structured representation (typically an AST) by applying a **context-free grammar (CFG)**. The grammar defines:

- **Nonterminals**: syntactic categories (expression, statement, declaration).
- **Terminals**: tokens (identifiers, keywords, operators).
- **Productions**: rules for expanding nonterminals.

Example grammar for arithmetic:

```
E → E + T | T
T → T * F | F
F → ( E ) | id | num
```

## 2. Top-down parsing: LL and recursive descent

**Top-down parsing** starts from the start symbol and expands toward the input. It predicts which production to use based on the next token.

### LL(k) parsing

**LL(k)** means the parser needs at most `k` tokens of lookahead to decide which production to apply. LL(1) is the most common.

- **First sets**: terminals that can begin a string derived from a nonterminal.
- **Follow sets**: terminals that can follow a nonterminal.
- **Parsing tables**: map (nonterminal, lookahead) → production.

### Recursive descent

Hand-written top-down parsers use **recursive descent**: each nonterminal becomes a function that parses its productions. This is:

- **Easy to write**: natural mapping from grammar to code.
- **Easy to debug**: stack traces map to grammar rules.
- **Flexible**: can handle context-sensitive features.

**Examples**: Rust's parser, Go's parser, many hand-written parsers.

### LL limitations

- **Left recursion**: `E → E + T` cannot be parsed top-down without transformation.
- **Limited lookahead**: LL(k) can't handle grammars requiring unbounded lookahead.

## 3. Bottom-up parsing: LR and LALR

**Bottom-up parsing** starts from the input and reduces to the start symbol. It uses a stack to track partially parsed constructs.

### LR(k) parsing

**LR(k)** means the parser needs at most `k` tokens of lookahead to decide whether to shift or reduce. LR(0), SLR, LALR(1), and canonical LR(1) are variants.

- **Shift**: push a token onto the stack.
- **Reduce**: replace stack symbols with a nonterminal via a production.

LR parsers can handle left recursion and more complex grammars than LL parsers.

### LALR(1) parsing

**LALR(1)** (Look-Ahead LR) is the most practical bottom-up parser. It merges LR(1) states with the same core to reduce table size. **bison/yacc** generate LALR(1) parsers.

### Ambiguity

A grammar is **ambiguous** if a string has multiple parse trees. Ambiguity causes:

- **Shift/reduce conflicts**: parser doesn't know whether to shift or reduce.
- **Reduce/reduce conflicts**: parser doesn't know which reduction to apply.

Ambiguous grammars must be disambiguated (e.g., `if` statement dangling else) or resolved by precedence rules.

## 4. Practical parsing strategies

### Parser generators

- **bison/yacc**: LALR(1) parser generators, generate C/C++ code.
- **ANTLR**: LL(*) parser generator, supports multiple target languages, handles left recursion.
- **Menhir**: OCaml-based LR parser generator, more powerful than yacc.
- **Coco/R**: generates recursive descent parsers from EBNF.

### Hand-written parsers

- **Recursive descent**: most common for hand-written parsers.
- **Pratt parsing**: efficient for expressions, handles precedence naturally.
- **Packrat parsing**: memoized recursive descent, linear time for PEGs.

### PEGs (Parsing Expression Grammars)

PEGs are a formalism for parsing that's more expressive than CFGs:

- **Ordered choice**: alternatives tried in order, first match wins.
- **No ambiguity**: PEGs always produce a unique parse (or fail).
- **Packrat parsing**: memoization makes PEG parsing linear time.

**Examples**: Rust uses a hand-written parser; JavaScript uses a recursive descent parser in V8.

## 5. Error recovery

Parsers must handle syntax errors gracefully:

- **Panic mode**: skip tokens until a synchronization point (e.g., semicolon).
- **Phrase-level recovery**: insert/delete tokens to continue parsing.
- **Error productions**: grammar rules for common errors.

Modern parsers produce detailed error messages with suggestions and source locations.

## 6. Performance considerations

- **Table-driven parsers**: LR/LALR use tables; can be slow but predictable.
- **Recursive descent**: direct code execution; can be faster but uses stack.
- **Packrat parsing**: memoization trades memory for speed.
- **Incremental parsing**: reparse only changed parts (for IDEs).

## 8a. Grammar ambiguity resolution

Ambiguous grammars must be disambiguated:

### Precedence and associativity

For expressions like `a + b * c`, precedence rules determine parse:

- **Precedence**: `*` binds tighter than `+`.
- **Associativity**: `a - b - c` parses as `(a - b) - c` (left-assoc) or `a - (b - c)` (right-assoc).

### Dangling else

`if (a) if (b) c; else d;` — does `else` belong to inner or outer `if`? Standard solution: associate `else` with nearest unmatched `if`.

### Ambiguity resolution strategies

- **Grammar rewriting**: transform ambiguous grammar to unambiguous equivalent.
- **Parser precedence**: bison/yacc support `%left`, `%right`, `%nonassoc`.
- **Semantic actions**: resolve ambiguity during AST construction.
- **PEG ordered choice**: try alternatives in order, first match wins.

## 8b. Error recovery in parsing

Parsers must handle syntax errors gracefully:

- **Panic mode**: skip tokens until a synchronization point (e.g., semicolon).
- **Phrase-level recovery**: insert/delete tokens to continue parsing.
- **Error productions**: grammar rules for common errors.
- **Backtracking**: try alternative parses (expensive).

Modern parsers produce detailed error messages with suggestions and source locations.

## 8c. Parser performance

- **Table-driven parsers**: LR/LALR use tables; can be slow but predictable.
- **Recursive descent**: direct code execution; can be faster but uses stack.
- **Packrat parsing**: memoization trades memory for speed.
- **Incremental parsing**: reparse only changed parts (for IDEs).

## 8d. Practical parser implementations

### bison/yacc

- **LALR(1)**: generates parsing tables.
- **C/C++ output**: generates parser code.
- **Error recovery**: built-in panic mode.
- **Precedence**: `%left`, `%right`, `%nonassoc`.

### ANTLR

- **LL(*)**: adaptive lookahead, handles left recursion.
- **Multiple targets**: Java, C#, Python, JavaScript, etc.
- **Tree construction**: generates parse trees.
- **Visitor pattern**: traverse parse trees.

### Recursive descent

- **Hand-written**: natural mapping from grammar to code.
- **Pratt parsing**: efficient for expressions, handles precedence naturally.
- **Packrat**: memoized recursive descent, linear time for PEGs.

## 10. Worked example: First and Follow sets

Computing First and Follow sets is the mechanical heart of LL(1) parser construction. Take the grammar:

```
S → A B c
A → a | ε
B → b | ε
```

**First sets** (terminals that can begin a string derived from each symbol):

- First(A) = {a, ε} — A can derive `a` or the empty string.
- First(B) = {b, ε}.
- First(S) = First(A) · First(B) with ε-propagation: since A can be ε, we include First(B); since B can be ε we continue — First(S) = {a, b, c}.

Formally: First(XY) = First(X) ∪ (First(Y) if ε ∈ First(X) else ∅), iterated to fixpoint.

**Follow sets** (terminals that can appear immediately after each nonterminal):

- Follow(S) = {$} (end of input).
- For production S → A B c: Follow(A) gets First(B) plus First(c) if B nullable → {b, c}. Follow(B) gets First(c) = {c}.

Result: Follow(A) = {b, c}, Follow(B) = {c}.

**LL(1) table** for S → A B c:

| Nonterminal | a | b | c | $ |
|---|---|---|---|---|
| S | S→ABc | S→ABc | S→ABc | |
| A | A→a | A→ε | A→ε | |
| B | | B→b | B→ε | |

Note A→ε is selected on lookahead `b` or `c` (because A is nullable, ε ∈ First(A) means we also check Follow(A)). The grammar is LL(1): no cell has two productions.

## 11. Worked example: building an LR(0) automaton

Consider the classic expression grammar (augmented):

```
S' → E
E  → E + T | T
T  → T * F | F
F  → ( E ) | id
```

LR(0) items are productions with a dot marking progress, e.g. `E → E • + T`. The automaton construction:

- **State 0** (closure of S' → •E): items include S'→•E, E→•E+T, E→•T, T→•T*F, T→•F, F→•(E), F→•id.
- **Goto on E** → State 1: {S'→E•, E→E•+T}. This state has a reduce item (S'→E•) *and* a shift item on `+` — the kernel of the dangling-else-style conflict that precedence must resolve.
- **Goto on T** → State 2: {E→T•, T→T•*F} — again shift on `*` vs reduce E→T.
- **Goto on F** → State 3: {T→F•} — pure reduce.
- **Goto on `(`** → State 4: {F→(•E)} plus closures.
- **Goto on id** → State 5: {F→id•} — pure reduce.

Each state corresponds to a set of viable prefixes. The **viable prefix property** — that the stack contents always form a viable prefix of some right-sentential form — is what makes LR parsing correct: the parser never needs to guess, only to decide shift vs. reduce using lookahead.

## 12. SLR, LALR(1), and canonical LR(1)

The LR(0) automaton above has no lookahead information; different algorithms add it back:

- **SLR(1)**: attach Follow(A) as lookahead for every reduce item A→α•. Simple (uses the LR(0) automaton + Follow sets), but too coarse — Follow sets over-approximate, producing conflicts that canonical LR avoids.
- **LALR(1)**: compute LR(1) lookaheads, then merge states with identical LR(0) cores. Same states as LR(0), better lookahead precision than SLR. This is what bison generates by default.
- **Canonical LR(1)**: keep all LR(1) states unmerged — maximum precision, largest tables. Rarely used directly; its lookahead sets are computed during LALR construction.

**Conflict example**: in State 1 above, on lookahead `+` we can shift (E→E•+T) or reduce S'→E• — but S'→E• only reduces on `$`, so LALR lookahead resolves it cleanly. SLR might use Follow(S') = {$} too, so this particular case is fine; the classic SLR failure is a grammar like `S → L = R | R` where Follow sets merge incompatible contexts.

## 13. Grammar transformations

Practical grammars are massaged into parseable form:

- **Left-recursion elimination**: `E → E + T | T` becomes `E → T E'`, `E' → + T E' | ε`. Required for LL parsers; LR handles left recursion natively.
- **Left factoring**: `A → αβ | αγ` becomes `A → α(β|γ)` — removes common prefixes that defeat LL(1).
- **Augmentation**: add `S' → S` so the start production is unique and the accept state is unambiguous.
- **Substitution**: inline single-use nonterminals to reduce table size.
- **Ambiguity resolution via precedence**: `%left '+'`, `%right '^'`, `%nonassoc '=='` in bison assigns precedence levels; conflicts resolve by comparing rule and token precedence — shift if token binds tighter, reduce if the rule does, error on `%nonassoc` ties.

These transformations are semantics-preserving *only if* the grammar's language is unchanged — left-factoring preserves the language, but precedence annotations change which parse is *chosen*, not the set of derivable strings.

## 14. Packrat parsing and PEGs in detail

**PEGs** differ from CFGs fundamentally: choice is *ordered* and *committed*. In `A → B / C`, if B matches even partially then fails, PEG backtracks into C — but once an alternative succeeds, later failure does not revisit it. This gives PEGs deterministic, linear-time parsing via memoization (packrat), at the cost of expressing some languages awkwardly (e.g., `a*` followed by `a` can never match the `a` — a classic PEG gotcha).

Formal property: every PEG denotes a unique parse or failure — PEGs are *unambiguous by construction*. This makes them attractive for languages where error messages matter less than predictable parsing (protocols, configuration formats, tree-sitter grammars).

**Packrat parsing** memoizes the result of each (nonterminal, position) pair, giving O(n) time at O(n·|G|) memory. For interactive tools that reparse on every keystroke, this predictability is worth the memory.

## 15. Error recovery strategies compared

| Strategy | Mechanism | Strengths | Weaknesses |
|---|---|---|---|
| Panic mode | Skip tokens to sync set (e.g., `;`, `}`) | Simple, O(1) recovery | Loses structure; cascades of errors |
| Error productions | Grammar rules for likely mistakes | Context-aware recovery | Requires anticipating errors |
| Phrase-level repair | Insert/delete/substitute minimal tokens | Finds "closest" valid program | Expensive; heuristic |
| Backtracking | Try alternative parses | Handles ambiguous input | Exponential worst case |
| GLR | Explore all parses in parallel, merge | Handles true ambiguity | Complex; memory heavy |

Modern compilers layer these: rustc uses a hand-written parser with panic-mode + error productions; Clang uses recursive descent with detailed diagnostics; GLR survives in niche tools (program translation, legacy code analysis).

## 16. Recursive descent vs. table-driven: a head-to-head comparison

| Dimension | Recursive descent / LL | LR / LALR (bison) |
|---|---|---|
| Grammar power | LL(k), must remove left recursion | Handles left recursion and broader CFG class |
| Table size | Small or none (direct code) | ACTION/GOTO tables, O(states × terminals) |
| Error messages | Excellent — full context at failure point | Generic "syntax error" unless customized |
| Extensibility | Trivial — it's just code; can peek arbitrary tokens | Grammar-driven; extensions need grammar changes |
| Parse speed | Fast (direct calls) | Table lookups; predictable |
| Ambiguity handling | Must eliminate upfront | Conflicts detected at generation time |
| Maintenance | Hand-written; must match grammar manually | Grammar is source of truth; actions embedded |

The empirical pattern in industry: **hand-written recursive descent dominates for languages with rich syntax and good error messages** (rustc, Go, Clang's C++ parser — which famously is *not* generated despite being LR-friendly). Generated parsers win for smaller languages, DSLs, and cases where table-driven correctness matters more than diagnostics.

ANTLR sits between: it generates adaptive LL(*) parsers — recursive-descent-style code with automatic lookahead computation (ALL(*) prediction, an improvement over LL(*) that handles some non-LL decisions by examining the full remaining input adaptively). ANTLR4 generates parsers in Java, C#, Python, JavaScript, Go, C++, Swift, and others, and its parse trees + visitor/listener API make it popular for DSLs and language prototyping.

## 17. GLR and generalized parsing

**GLR parsing** (Generalized LR) handles *any* CFG, including ambiguous ones, by forking the parse stack whenever a conflict arises and exploring all branches in parallel. When branches merge or die, the result is either a unique parse or an explicit ambiguity representation (a packed shared parse forest, or PSG — packed shared graph).

Applications:

- **Natural language processing**: genuinely ambiguous sentences need all parses ranked, not one arbitrary choice.
- **Program translation / legacy migration**: ambiguous or dialect-mixed code can't be forced into one grammar.
- **Biological sequence parsing**: RNA secondary structure prediction uses GLR-style approaches.

Cost: worst-case exponential time and memory; practical GLR implementations (Bison's GLR mode, Elkhound, GLR*) use heuristics — merge isomorphic stacks, discard dominated branches, cap ambiguity.

## 18. Lookahead mechanisms compared

- **Fixed lookahead LL(k)/LR(k)**: examine k tokens; k must be bounded and small.
- **Unbounded but deterministic**: some grammars need "as much as needed" — e.g., C's `int (*f())[3]` requires tracking bracket depth.
- **ALL(*)**: ANTLR's adaptive prediction — simulates the ATN over remaining input to arbitrary depth until a decision is forced; falls back to full-context (SLL→LL) when ambiguous.
- **Backtracking**: try parse, on failure rewind — exponential worst case, fine for small inputs or PEGs with memoization.
- **Scannerless parsing**: skip the lexer entirely (parsing characters directly) — used in some DSLs and language workbenches; loses clean token boundaries and error quality.

## 19. Measuring parser quality

Parser evaluation goes beyond "does it accept the language":

- **Coverage**: fraction of a real-world corpus parsed without error — the standard metric for grammar completeness. Tree-sitter grammars are graded on corpus pass rates; rustc's parser is tested against the entire Rust ecosystem.
- **Error quality**: does the first reported error point at the actual mistake? Metrics include error-position distance (how many tokens after the true error does the parser notice?), cascade count (how many follow-on errors per root cause), and suggestion accuracy.
- **Recovery completeness**: after an error, does the parser resynchronize quickly? A parser that reports 30 cascading errors for one missing semicolon fails here.
- **Performance**: tokens/second throughput; table-driven parsers are predictable, recursive descent is usually faster on well-formed input, and packrat/GLR trade memory for robustness.
- **Incrementality**: for IDE use, reparse time after a one-character edit — tree-sitter's incremental parsing reuses unchanged subtrees, typically achieving 10–100× speedups on large files.
- **Grammar maintainability**: how painful is it to add a new syntactic construct? Recursive descent wins here — adding a keyword is a new function; in an LR grammar it can cascade into new conflicts.

A useful mental model: the parser is the compiler's **user interface**. Its throughput matters less than its diagnostics, because a compiler that is 2× faster but reports "syntax error" with no location is a worse product than one that is 2× slower but pinpoints the mistake with a suggested fix.

These metrics explain why "which parser is best" has no universal answer: a compiler optimizing for error-message quality chooses differently than a build tool optimizing for throughput, which chooses differently than an IDE optimizing for incrementality.

## 20. Exercises and further reading

1. Compute First/Follow for `S → A a | b B c`, `A → d*`, `B → ε | B b`. Build the LL(1) table.
2. For the expression grammar above, construct the LR(0) automaton for input `( id + id ) * id` and show each shift/reduce decision.
3. Convert the left-recursive `E → E - T | T` to right-recursive form and show the parse of `a - b - c` differs in associativity — explain why.
4. Write a PEG grammar for balanced parentheses and explain why `&( '(' )` predicates matter.
5. Further reading: Aho et al. Ch. 4–5; the bison and ANTLR manuals; "Parsing Techniques" by Grune & Jacobs.

## 21. Summary

Parsing is the bridge between tokens and structure. Top-down (LL, recursive descent) and bottom-up (LR, LALR) approaches have different strengths; practical compilers often use a mix. Understanding grammar ambiguity, lookahead, and error recovery is essential for compiler implementers.
