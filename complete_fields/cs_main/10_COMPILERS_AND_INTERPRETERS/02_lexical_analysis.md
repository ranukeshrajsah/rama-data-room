---
id: comp-lexical-analysis
title: "Lexical Analysis: From Characters to Tokens"
domain: compilers_and_interpreters
subdomain: front_end
target_field: 10_COMPILERS_AND_INTERPRETERS
abstract: "Treatise on lexical analysis (scanning): regular expressions, finite automata, tokenization, longest-match and maximal-munch rules, symbol tables, and the interface between lexical and syntax analysis. Covers DFA-based scanners, lexical errors, and practical scanner generators (flex, lex)."
keywords: [lexical-analysis, scanner, token, regular-expression, dfa, flex, maximal-munch]
agent: agent_langs_compilers
verification_status: primary_sources_reviewed
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Aho, Lam, Sethi, Ullman — Compilers: Principles, Techniques, and Tools (Ch. 3)"
  - "flex manual"
evidence_class: mathematically_proven
related: [comp-parsing, comp-compiler-architecture, comp-abstract-syntax-trees]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/10_COMPILERS_AND_INTERPRETERS/02_lexical_analysis.md
document_type: document
last_reviewed: 2026-11-25
---

# Lexical Analysis: From Characters to Tokens


## 1. The role of the lexer

Lexical analysis (scanning) is the first phase of compilation. It converts a stream of characters into a stream of **tokens** — meaningful units like identifiers, keywords, operators, and literals. The lexer:

- Skips whitespace and comments.
- Recognizes tokens via regular expressions.
- Tracks source positions for error reporting.
- Maintains a **symbol table** for identifiers.

The output feeds the parser, which operates on tokens rather than characters.

## 2. Regular expressions and finite automata

Token patterns are typically specified as **regular expressions**. Each regex can be converted to a **deterministic finite automaton (DFA)** that recognizes the language.

### Example: identifier pattern

```
letter = [a-zA-Z_]
digit = [0-9]
identifier = letter (letter | digit)*
```

This regex translates to a DFA with states for "start", "in identifier", and "accept".

### Scanner generation

Tools like **flex** (lexical analyzer generator) take regex specifications and produce C code for a scanner. The generated code simulates a DFA, achieving linear-time scanning.

## 3. Maximal munch and longest match

When multiple patterns could match at a position, the lexer applies **maximal munch**: choose the longest match. If multiple patterns match the same length, choose the one listed first (priority rule).

Example:

```
"if"       keyword
[a-zA-Z_][a-zA-Z0-9_]*  identifier
```

For input `ifx`, maximal munch matches `ifx` as an identifier (longer than `if` keyword).

### Keywords vs. identifiers

Keywords are usually recognized as identifiers first, then looked up in a keyword table. This avoids duplicating keyword patterns in the regex.

## 4. Token types

Typical token categories:

- **Keywords**: `if`, `while`, `return`, `class`.
- **Identifiers**: user-defined names.
- **Constants**: integer literals, float literals, string literals, character literals.
- **Operators**: `+`, `-`, `*`, `/`, `=`, `==`, `!=`, `<`, `>`.
- **Punctuation**: `(`, `)`, `{`, `}`, `;`, `,`.
- **Special tokens**: EOF, newline (for whitespace-sensitive languages).

## 5. Symbol table

The lexer maintains a **symbol table** mapping identifier strings to token information:

- **Lexeme**: the actual string (e.g., `foo`).
- **Token type**: identifier, keyword, etc.
- **Value/attributes**: type information, scope, location.

The symbol table is shared with the parser and later phases for semantic analysis.

## 6. Lexical errors

Lexical errors occur when input doesn't match any pattern:

- **Illegal characters**: `@`, `#`, `$` (in languages where they're not valid).
- **Malformed literals**: `123abc`, `"unclosed string`.
- **Maximal munch failures**: `1.2.3` might tokenize as `1.2` then `.3`.

Error recovery: skip the offending character and continue, or abort with a diagnostic.

## 7. Lexical analysis in whitespace-sensitive languages

Languages like Python and Haskell use **significant whitespace**. The lexer must emit tokens for indentation and newlines:

- **Python**: emits `INDENT`, `DEDENT`, `NEWLINE` tokens based on indentation.
- **Haskell**: uses layout rules to insert virtual braces.

This complicates the lexer but enables cleaner syntax.

## 8. Practical scanner implementation

### Hand-written scanners

For simple languages, hand-written scanners using `if`/`switch` may suffice. For complex languages, DFA-based scanners are more maintainable.

### Scanner generators

- **flex**: generates C scanners from regex specs.
- **lex**: original Unix tool, less powerful.
- **re2c**: generates scanners from regex, supports multiple languages.

### Case studies

- **CPython**: hand-written tokenizer with Unicode support.
- **Java**: `java.util.regex` for patterns, custom tokenizer for source.
- **Rust**: hand-written lexer in `rustc_lexer` crate.

## 9a. DFA construction and optimization

Converting regex to DFA:

1. **Regex → NFA**: Thompson's construction (each regex operator → NFA fragment).
2. **NFA → DFA**: subset construction (each DFA state = set of NFA states).
3. **DFA minimization**: Hopcroft's algorithm or table-filling.

### Example: identifier pattern

```
[a-zA-Z_][a-zA-Z0-9_]*
```

NFA states: start, in-identifier, accept.
DFA states: same (simple pattern).

### Optimization techniques

- **DFA minimization**: merge equivalent states.
- **Table compression**: sparse tables for large DFAs.
- **Perfect hashing**: for keyword recognition.
- **DFA caching**: reuse DFAs across scanners.

## 9b. Lexical analysis in practice

### Hand-written scanners

For simple languages, hand-written scanners using `if`/`switch` may suffice. For complex languages, DFA-based scanners are more maintainable.

### Scanner generators

- **flex**: generates C scanners from regex specs.
- **lex**: original Unix tool, less powerful.
- **re2c**: generates scanners from regex, supports multiple languages.

### Case studies

- **CPython**: hand-written tokenizer with Unicode support.
- **Java**: `java.util.regex` for patterns, custom tokenizer for source.
- **Rust**: hand-written lexer in `rustc_lexer` crate.
- **Go**: hand-written scanner in `go/scanner` package.

## 9c. Lexical errors and recovery

Lexical errors occur when input doesn't match any pattern:

- **Illegal characters**: `@`, `#`, `$` (in languages where they're not valid).
- **Malformed literals**: `123abc`, `"unclosed string`.
- **Maximal munch failures**: `1.2.3` might tokenize as `1.2` then `.3`.

Error recovery strategies:

- **Skip character**: ignore offending character, continue.
- **Skip token**: ignore entire token, continue.
- **Panic mode**: skip until synchronization point.
- **Abort**: stop compilation with error.

## 9d. Lexical analysis performance

Scanner performance matters for large codebases:

- **DFA simulation**: O(n) time, O(1) space per character.
- **Table-driven**: fast lookup, cache-friendly.
- **Hand-optimized**: special-case common tokens (identifiers, numbers).
- **Unicode**: UTF-8 decoding adds overhead.

## 10a. Scanners in modern compilers

Production compilers rarely use generated scanners for the whole language; they hand-write or hybridize:

- **Clang**: hand-written `Lexer` class with fast paths for identifiers, numbers, and comments; uses `IdentifierTable` (a perfect-hash-like structure) for keyword lookup.
- **rustc**: `rustc_lexer` is a standalone, lossless lexer that produces tokens without skipping whitespace — the parser reconstructs trivia. This enables rust-analyzer's IDE features.
- **Go**: `go/scanner` produces a full token stream with positions; the parser (`go/parser`) consumes it.
- **TypeScript**: scanner is part of the single-pass parser; tokens carry `pos`/`end` for source maps.

The trend: scanners are becoming libraries that preserve full fidelity (lossless token streams) so that IDEs can reuse them for highlighting, folding, and navigation — not just for compilation.

## 10b. Unicode and encoding

Modern languages support Unicode:

- **UTF-8**: variable-length encoding, dominant on web.
- **UTF-16**: Java, JavaScript strings.
- **UTF-32**: some languages (Python 3 uses flexible representation).

Lexer must handle:

- **Unicode identifiers**: `π`, ``, `😀`.
- **Unicode whitespace**: non-breaking space, etc.
- **Unicode normalization**: NFC, NFD, NFKC.

## 10c. Lexical analysis and tooling

Lexical analysis enables:

- **Syntax highlighting**: tree-sitter, TextMate grammars.
- **Code completion**: IDEs need token stream.
- **Error recovery**: parsers need token boundaries.
- **Refactoring**: tools need precise locations.

## 12. Formal foundations: from regex to DFA

### 12.1 Regular expressions as formal languages

A **regular expression** over an alphabet Σ denotes a set of strings (a regular language). The formal definition is inductive:

- **Base cases**: ∅ denotes the empty language; ε denotes the language containing only the empty string; a single character `a ∈ Σ` denotes `{a}`.
- **Inductive cases**: if r and s are regular expressions denoting languages L(r) and L(s), then:
  - `r | s` (alternation) denotes L(r) ∪ L(s)
  - `rs` (concatenation) denotes {xy | x ∈ L(r), y ∈ L(s)}
  - `r*` (Kleene star) denotes ∪_{i≥0} L(r)^i
  - `r+` denotes L(r)L(r)*, and `r?` denotes L(r) ∪ {ε}

**Theorem (regular languages are closed under the operations above).** The class of regular languages is closed under union, concatenation, and Kleene star — which is precisely why these operations are safe in token specifications: every regular expression can be recognized by a finite automaton.

### 12.2 NFA construction (Thompson's construction)

Given a regular expression r, Thompson's construction produces an NFA N(r) with a single start state and a single accept state, using only ε-transitions:

- **Literal `a`**: two states, one transition on `a`.
- **Concatenation `rs`**: connect accept of N(r) to start of N(s) via ε.
- **Alternation `r|s`**: new start with ε-branches to both, new accept collecting both.
- **Star `r*`**: new start that can ε-skip to accept (zero iterations) or enter N(r) and loop back.

The construction yields an NFA with at most 2|r| states — linear in the regex size. NFAs are convenient to build but not to execute directly, since a state may have multiple transitions on the same input symbol.

### 12.3 Subset construction: NFA → DFA

The **subset construction** determinizes an NFA by treating each DFA state as the *set* of NFA states reachable after reading a given prefix. Formally, for NFA N = (Q, Σ, δ, q₀, F), the DFA has states ⊆ Q; the transition on symbol a from state S is:

```
δ'(S, a) = { q' | ∃q ∈ S : q' ∈ δ(q, a) }   (plus ε-closure)
```

The ε-closure of a state set is the set of all states reachable via ε-transitions. The start state is ε-closure({q₀}); accept states are any sets containing an NFA accept state.

**Key fact**: an NFA with n states yields a DFA with at most 2^n states. The bound is tight in the worst case (e.g., the classic (a|b)*a(a|b)^n pattern needs 2^{n+1} states), but for practical token patterns the blow-up is small because token regexes are typically simple.

### 12.4 DFA minimization

After determinization, equivalent states are merged. Two states are equivalent if they accept the same language — i.e., for every input string, both states either accept or reject together. **Hopcroft's algorithm** computes the minimal DFA in O(n log n) time by partition refinement:

1. Start with the partition {accept states, non-accept states}.
2. Repeatedly split blocks: two states in the same block go to different blocks if some symbol leads them to states in different blocks.
3. Stop when the partition is stable; each block becomes one DFA state.

Minimization matters because scanner tables are indexed by state; halving the states halves the table size and improves cache behavior.

### 12.5 Table-driven scanner execution

A DFA scanner is a tight loop over the transition table T[state][char]:

```
state ← q₀
for each char c in input:
    state ← T[state][c]
    if state = dead: error()
    if state is accepting: record longest match
```

Two representations dominate:

- **Full table**: |Q| × |Σ| entries — fast lookup but memory-heavy for Unicode alphabets (|Σ| can be ~1M code points).
- **Sparse/compressed tables**: store only non-dead transitions (flex uses equivalence classes of characters to compress columns, plus `yy_ec` mapping each input char to a small class index). This reduces memory dramatically while keeping lookup O(1).

For Unicode-aware scanners, the input character is first mapped through a table to a **character equivalence class** — all characters in a class behave identically in the DFA — which keeps tables small even for large alphabets.

## 13. Maximal munch: a correctness argument

The **maximal munch** (longest-match) rule is not arbitrary; it is required for correctness in most languages. Consider C's `>>=` vs `>` `>=` tokens, or C++'s `>>` in templates. If the lexer did not take the longest match, `a >>= b` could tokenize as `a > >= b` — a syntactic error or, worse, silently different semantics.

**Priority rule** handles ties: when two patterns match the same-length string, the pattern listed first in the specification wins. This is how keywords are distinguished from identifiers of equal length — `if` matches both `if` (keyword) and `[a-z]+` (identifier); listing the keyword pattern first makes `if` a keyword while `iffy` remains an identifier via maximal munch.

A subtle consequence: maximal munch can *create* errors that shortest-match would avoid. In C, `x = 1.5e` — the lexer reads `1.5e` as a malformed floating literal rather than `1.5` followed by identifier `e`. Language designers accept this trade-off because predictable token boundaries matter more than graceful recovery from malformed literals.

## 14. Scanner specification example

A minimal flex specification for a toy language:

```
%{
#include <stdio.h>
%}
DIGIT    [0-9]
ID       [a-zA-Z_][a-zA-Z0-9_]*
%%
{DIGIT}+        { printf("INT %s\n", yytext); }
{ID}            { printf("ID  %s\n", yytext); }
"if"|"else"|"while"|"return" { printf("KW  %s\n", yytext); }
[ \t\n]+        ;                 /* skip whitespace */
"//".*          ;                 /* skip comments */
.               { printf("PUNCT %s\n", yytext); }
%%
```

flex converts each regex to an NFA, unions them under a common start state, determinizes, minimizes, and emits a `yylex()` function plus compressed tables (`yy_accept`, `yy_ec`, `yy_meta`, `yy_base`, `yy_def`, `yy_nxt`, `yy_chk`). The generated scanner runs in linear time — O(n) over the input — because each character causes exactly one DFA transition.

## 15. Preprocessing and multi-phase lexing

Real-world lexers do more than recognize tokens:

- **Line splicing**: C/C++ delete backslash-newline pairs before tokenization.
- **Digraphs/trigraphs**: alternative spellings (`??/` → `\`) expanded early.
- **Raw strings**: C++ `R"(...)"` and Python `r"..."` change literal scanning rules.
- **Encoding detection**: BOM sniffing, UTF-8 validation.
- **Shebang lines**: `#!/usr/bin/env python` skipped as a comment.
- **Preprocessor tokens**: in C, the preprocessor runs before lexing proper and can splice macro expansions into the token stream — which is why `MACRO()` can produce tokens the lexer never saw in the source text.

Languages with **context-sensitive lexing** go further: C++ needs to distinguish `>>` as two `>` tokens inside template argument lists (`vector<vector<int>>`), which a pure lexer cannot decide; modern C++ lexers use feedback from the parser ("lex `>` as `>` in this context") or maximal-munch with parser-aware tie-breaking.

## 16. Token stream interface to the parser

The lexer–parser interface is a contract worth specifying precisely:

- **Token record**: `(kind, lexeme, start_pos, end_pos)` where positions are (file, line, column) or byte offsets.
- **Lookahead buffer**: parsers need 1–k tokens of lookahead; the lexer must support `peek(k)` without consuming.
- **Error channel**: lexical errors are reported but scanning may continue (skip the bad character) so the parser sees a usable stream.
- **EOF token**: explicit end-of-input marker.
- **Trivia preservation** (optional): whitespace/comments retained for formatters and IDEs — rustc's lexer is deliberately lossless for this reason.

Designing this interface well is what makes tools like tree-sitter, rust-analyzer, and clangd possible: they reuse the same token stream for highlighting, completion, and diagnostics that the compiler uses for parsing.

## 17. Position tracking and token attributes

Every token must carry enough metadata for downstream phases:

- **Source position**: (source file, line, column) or byte offset. Column tracking requires care with tabs (expand to 8-column stops, as gcc does) and with multi-byte UTF-8 characters (a "column" is usually a character offset, not a byte offset — clang counts UTF-8 code units differently from rustc, which counts chars).
- **Token kind**: the syntactic category — keyword, identifier, literal kind (int/float/string/char), punctuation, operator.
- **Semantic value**: for identifiers, a pointer/index into the symbol table; for literals, the parsed value or a reference to the lexeme (big integers and long strings usually stay as lexemes and are converted lazily by Sema).
- **Flags**: `is_raw_string`, `has_escape`, `suffix` (e.g., `10u`, `1.5f`), `is_raw_identifier` (`r#type` in Rust).

Storing semantic values directly in tokens (rather than re-looking-up lexemes later) is a common optimization: clang's `Token` stores the identifier's `IdentifierInfo*` pointer so Sema never re-hashes the string.

## 18. Lexer performance engineering

Scanning is memory-bandwidth-bound on large files; production lexers use several tricks:

- **Word-at-a-time classification**: classify 8 bytes at once with SWAR bit tricks or SIMD to skip whitespace/comments faster than per-character DFA steps. Clang's lexer has a fast path that skips large runs of whitespace and plain-ASCII identifiers using word operations.
- **Buffered input**: read chunks (e.g., 4KB) into a buffer rather than `getc()` per character — stdio `getc_unlocked` or custom buffers are 10–100× faster than unbuffered I/O.
- **UTF-8 fast path**: ASCII is a subset of UTF-8; validate only non-ASCII sequences. rustc's lexer decodes UTF-8 manually and only pays the cost when bytes ≥ 0x80 appear.
- **Keyword lookup**: perfect hashing or trie-based `IdentifierTable` — a single hash lookup per identifier, not per character.
- **Avoiding copies**: tokens reference the original buffer (`yytext` points into the input, not a copy) — flex's default `yytext` is a pointer into the buffer, though `%pointer` vs `%array` changes this.

A well-tuned DFA scanner processes ~1 GB/s on modern hardware; hand-written lexers with fast paths can exceed that for typical code (which is mostly ASCII identifiers, whitespace, and punctuation).

## 19. Common lexer pitfalls and real-world bugs

- **The `>>` problem** (C++ templates): `vector<vector<int>>` — maximal munch produces `>>`, which the parser must sometimes re-split into two `>` tokens. Solutions: lexer hack (`> >` with space always works), parser feedback, or C++11's grammar change making `>>` always two closers in template context.
- **Maximal munch vs. validity**: Fortran's `1.0.0` complex-number literals vs. C's malformed floats; Fortran allows `1.0.0` as complex (real.imag), C rejects it — same characters, different tokenization rules.
- **Line splicing order**: C deletes `\`-newline *before* tokenization, so `"foo\` newline `bar"` is one string; getting the order wrong breaks string literals.
- **Unicode identifiers**: `int π = 3;` is legal in some languages (Rust, Python 3); XID_Start/XID_Continue properties from Unicode define validity — a hand-rolled `[a-zA-Z_]` check silently rejects valid code.
- **Significant whitespace**: Python's lexer must compute indentation *before* knowing whether a newline ends a logical line (inside brackets, newlines are ignored) — a small state machine tracking bracket depth.
- **Heredocs and raw strings**: Python `"""..."""` and Rust `r#"..."#` require the lexer to scan for a *terminator pattern*, not a single character — maximal munch alone doesn't suffice; these are usually special-cased before the DFA.

## 20. Exercises and further reading

1. Build the NFA for `(a|b)*abb` by Thompson's construction, determinize it by hand, and count the DFA states. Compare with the minimal DFA.
2. Write a maximal-munch lexer for numbers with patterns `INT`, `FLOAT`, `EXP` (e.g., `1e5`). Show how `1e` tokenizes and explain whether that is desirable.
3. Implement character-class compression for a Unicode-aware DFA: group code points that have identical transition behavior.
4. Explain why keywords-as-identifiers-plus-table is preferred over separate keyword regexes in generated scanners. What are the performance implications?
5. Further reading: Aho et al., *Compilers* Ch. 3; the flex manual; Russ Cox's articles on regular expressions and lexers ("Regular Expression Matching Can Be Simple And Fast").

## 21. Summary

Lexical analysis is the foundation of compilation, converting characters to tokens via regular expressions and finite automata. Understanding maximal munch, symbol tables, and lexical errors is essential for compiler implementers and language designers.
