---
id: st-12-09
title: "Static and Dynamic Analysis: Automated Code Inspection"
domain: "Software Testing"
subdomain: "Static and Dynamic Analysis"
abstract: "A treatment of automated code analysis techniques: static analysis (without execution — compilers, linters, type checkers, formal static analyzers), dynamic analysis (with execution — profilers, sanitizers, runtime monitors), the categories of defects each detects, major tools (SonarQube, ESLint, Pylint, Checkstyle, Coverity, Infer, CodeQL), the shift-left value of static analysis in CI/CD, security analysis (SAST, DAST, IAST, RASP), and the limitations and false-positive problem of automated analysis."
keywords: [static analysis, dynamic analysis, linters, SAST, DAST, IAST, SonarQube, ESLint, Pylint, Infer, CodeQL, false positives, shift-left]
agent: "agent_se_testing"
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Chess & McGraw, 'Static Analysis for Security', IEEE Security & Privacy 2004"
  - "Facebook Infer documentation"
  - "SonarQube documentation"
  - "NIST SAMATE static analysis reports"
evidence_class: "widely_accepted_practice"
related: ["st-12-06", "st-12-12", "st-12-01", "st-12-14"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/12_SOFTWARE_TESTING/09_static_and_dynamic_analysis.md
document_type: document
last_reviewed: 2026-11-25
---

# Static and Dynamic Analysis



## 1. The Analysis Spectrum

Automated code analysis detects defects without (or with minimal) manual testing. **Static analysis** examines code *without executing it* — reading source, bytecode, or binary to find patterns indicating bugs, vulnerabilities, or quality issues. **Dynamic analysis** examines code *during execution* — monitoring runtime behavior to detect errors that only manifest at runtime (memory errors, race conditions, performance problems). Both complement testing: they find defects systematically rather than by example.

## 2. Static Analysis

Static analyzers parse and analyze code to detect:

- **Definite bugs**: null pointer dereferences, division by zero, unreachable code, unused variables — high-confidence findings.
- **Potential bugs**: resource leaks, race conditions, unchecked return values — require context to confirm.
- **Code quality**: complexity metrics, duplication, naming violations, style violations.
- **Security vulnerabilities**: injection flaws, hardcoded secrets, insecure cryptography, path traversal — the SAST (Static Application Security Testing) category.

**Analysis techniques**: pattern matching (find known-bad patterns), dataflow analysis (track values through the program), type analysis (verify type safety), abstract interpretation (reason about all possible executions), theorem proving (formal verification of properties).

**Tools**: **SonarQube** (the most widely deployed — code quality + security across languages), **ESLint** (JavaScript/TypeScript), **Pylint/Pyright/mypy** (Python), **Checkstyle/SpotBugs/PMD** (Java), **RuboCop** (Ruby), **Clang Static Analyzer** (C/C++), **Infer** (Facebook — automated deduction of memory safety, concurrency, and security properties at scale), **CodeQL** (GitHub — semantic code analysis treating code as a database, excellent for security queries).

## 3. Dynamic Analysis

Dynamic analyzers instrument running code to detect runtime errors:

- **Memory errors**: buffer overflows, use-after-free — AddressSanitizer (ASan), Valgrind.
- **Race conditions**: data races, deadlocks — ThreadSanitizer (TSan), Helgrind.
- **Undefined behavior**: signed overflow, misaligned access — UBSan.
- **Uninitialized memory**: MemorySanitizer (MSan).
- **Performance problems**: profilers (perf, gprof, py-spy, async-profiler) identifying hotspots.
- **Coverage**: which code paths execute — gcov, JaCoCo, coverage.py (see coverage treatise).

Dynamic analysis catches what static analysis cannot: bugs requiring specific runtime conditions, concurrency bugs, memory corruption, performance issues. Its cost: requires execution (slower than static), may need test inputs to trigger paths.

## 4. Security Analysis: SAST, DAST, IAST, RASP

The security testing taxonomy:

- **SAST (Static Application Security Testing)**: static analysis for vulnerabilities — finds injection, XSS, insecure deserialization, hardcoded credentials. Fast, early, but high false-positive rates and misses runtime-context vulnerabilities.
- **DAST (Dynamic Application Security Testing)**: black-box testing of running applications — sends malicious inputs, observes responses. Finds exploitable vulnerabilities but only those reachable through the attack surface; requires running app.
- **IAST (Interactive Application Security Testing)**: combines static and dynamic — instruments the app during testing to correlate code paths with attack attempts. Higher accuracy, requires agent instrumentation.
- **RASP (Runtime Application Self-Protection)**: security controls embedded in the application runtime — detects and blocks attacks in production. Last line of defense.

Modern security programs layer these: SAST in CI (every commit), DAST in staging (pre-release), IAST for critical apps, RASP in production.

## 5. The False Positive Problem

Static analysis's biggest practical challenge: **false positives** — findings that aren't real bugs. A linter flagging every `==` might catch real bugs but also flag intentional comparisons; a security scanner flagging every `eval` misses context. False positives erode trust: developers learn to ignore analyzer output — the "boy who cried wolf" problem. Mitigations: tune rules per project, suppress known-false-positives with justification, focus on high-confidence rules, and measure precision (what percentage of findings are real). A noisy analyzer is worse than none — it trains developers to ignore all findings.

## 6. Shift-Left and Analysis in CI/CD

Static analysis's highest-value deployment is **shift-left** — running analyzers on every commit/PR in CI:

- **Pre-commit hooks**: fast linters on staged files — catches issues before commit.
- **CI pipeline**: comprehensive analysis on every PR — SonarQube quality gates, security scans, complexity checks.
- **IDE integration**: real-time feedback while coding — ESLint, Pylint, SonarLint in editors.

The economics: a bug caught by static analysis in development costs minutes; the same bug caught in production costs hours/days. Static analysis is the cheapest defect detection available — running continuously, it catches defects at the earliest possible point.

## 7. Limitations

Static analysis cannot: understand business logic (is this comparison correct?), verify requirements (does the code do what was asked?), find logic errors requiring domain knowledge, or analyze dynamic behavior (race conditions, performance). Dynamic analysis cannot: find bugs in unexecuted paths, analyze code without running it, or scale to large codebases as efficiently as static analysis. Both are complements to testing, not replacements — analysis finds defects systematically; testing finds them empirically.

## 8. Summary

Static and dynamic analysis automate defect detection: static analysis reads code without executing it (finding bugs, quality issues, vulnerabilities), dynamic analysis monitors execution (finding runtime errors, memory bugs, performance problems). Their integration into CI/CD — linters on every commit, security scans on every PR — represents the cheapest, earliest defect detection available. Their limitation: they find structural and runtime defects, not logical errors — testing remains necessary for behavioral verification.

## Extended Material

## 9. Formal Foundations: How Static Analyzers Reason

Modern static analyzers are not merely pattern matchers; they implement program-analysis algorithms descended from compiler theory and formal methods. Understanding these foundations clarifies both their power and their limits.

### 9.1 Abstract Interpretation

**Abstract interpretation**, introduced by Patrick Cousot and Radhia Cousot in 1977, is the theoretical framework underlying most sound static analyzers. The idea: instead of reasoning about the program's concrete execution (an infinite or astronomically large set of states), reason about an *abstract* semantics in which sets of concrete values are collapsed into abstract values. A program point is annotated with an abstract state — for example, "variable `x` is either `null` or a pointer" rather than tracking every possible concrete value.

The transfer functions of the analysis compute how abstract states evolve across program constructs. The result is a **fixpoint computation**: the analyzer iterates over the program's control-flow graph, propagating abstract states until no new information appears. Because each abstract domain has finite height, termination is guaranteed.

**Soundness** is the key property: a sound analyzer never misses a real bug of the class it analyzes (no false negatives for that class), at the price of possible false positives — abstract values may over-approximate, flagging programs that are actually safe. Infer, for example, is deliberately sound for memory-safety properties: every null dereference it reports is a real possibility unless the abstraction was too coarse.

### 9.2 Dataflow Analysis Framework

The classical dataflow framework (Reaching Definitions, Available Expressions, Live Variables, Very Busy Expressions) provides the computational skeleton:

1. **Meet operator**: combines abstract states at control-flow joins (union for may-analyses, intersection for must-analyses).
2. **Transfer function**: computes output state from input state for each statement.
3. **Fixpoint iteration**: repeatedly apply transfer functions until convergence.
4. **Lattice**: the partially ordered set of abstract values, whose height bounds iteration count.

A **may-analysis** (e.g., "is `x` possibly null here?") answers existential questions and uses union at joins; a **must-analysis** (e.g., "is `x` definitely initialized?") answers universal questions and uses intersection. Most bug-finding analyses are may-analyses — they flag possibilities, leaving humans to confirm exploitability.

### 9.3 Taint Analysis and Sanitizers

**Taint analysis** tracks whether data derived from untrusted sources (user input, network, files) can reach sensitive sinks (SQL queries, shell commands, HTML output) without passing through a sanitizer. This is the engine behind SAST injection detection: the analyzer builds a source→sink graph and reports paths lacking sanitization.

**Sanitizer insertion** is a complementary static technique: rather than proving safety, the analyzer inserts runtime checks that abort on violation — bounds checks for array accesses, null checks before dereference. This is how ASan, UBSan, and MSan work, and how `-D_FORTIFY_SOURCE` and Java's assertions operate.

## 10. Worked Example: Null-Pointer Analysis

Consider this Java fragment:

```java
String name = request.getParameter("name");   // may return null
int len = name.length();                       // possible null dereference
```

A nullness analyzer proceeds as follows. The abstract domain is `{Null, NonNull, MaybeNull}` per program point. Transfer for `getParameter`: output `MaybeNull` (library contract). At the dereference, the state is `MaybeNull`, which intersects the "must be NonNull" requirement — a warning is emitted with the path `getParameter → dereference` as evidence. A second variant where `name` is checked (`if (name != null)`) shows the join producing `NonNull` on the guarded path — no warning. This illustrates why path-sensitive analysis reduces false positives: the analyzer distinguishes states along different paths.

## 11. Static Analysis Tool Landscape

| Tool | Language(s) | Approach | Strengths | Weaknesses |
|---|---|---|---|---|
| SonarQube | ~30 languages | Pattern + rule engine + some dataflow | Quality gates, dashboards, security hotspots | Deep interprocedural analysis limited; commercial tiers gate features |
| ESLint | JS/TS | AST rules, plugins | Fast, huge ecosystem, IDE integration | Mostly syntactic; type-aware rules need TS |
| Pylint / Ruff | Python | AST rules | Fast (Ruff), comprehensive (Pylint) | Limited interprocedural; type errors need mypy/pyright |
| mypy / Pyright | Python | Type inference, gradual typing | Finds type errors statically | False positives on dynamic code; gradual typing trade-offs |
| Infer | Java, C, Obj-C, JS | Separation-logic–based automated deduction | Scales to Facebook-scale codebases; finds real bugs | Requires build integration; domain-specific |
| CodeQL | Many | Treats code as a database; query language | Excellent for security queries; variant analysis | Requires query authoring; analysis cost |
| Clang Static Analyzer / clang-tidy | C/C++ | Dataflow + checker framework | Catches real bugs; compiler-integrated | C/C++ complexity limits precision |
| SpotBugs / PMD / Checkstyle | Java | Bytecode/AST rules | Mature; integrates with build | Bytecode loses some source context |

**Variant analysis** deserves special mention: because CodeQL models code semantically, a query written to find one instance of a bug pattern (say, a specific SQL-injection shape found in review) can be run across an entire codebase or even an open-source corpus to find all sibling instances — a uniquely powerful workflow.

## 12. Dynamic Analysis in Depth

### 12.1 Sanitizer Mechanics

AddressSanitizer works by shadowing memory: each application byte is mapped to shadow bytes recording whether it is addressable, and redzones surround allocations. Every load/store is checked against shadow memory; a poisoned access aborts with a stack trace. The overhead (~2× time, ~3× memory for ASan) makes it suitable for testing, not production — which is exactly where it belongs.

ThreadSanitizer similarly tracks vector clocks per memory location to detect happens-before violations: two unsynchronized accesses to the same location, at least one a write, with no happens-before edge between them constitute a data race. TSan's precision depends on complete happens-before information — uninstrumented libraries produce false positives, which is why whole-program instrumentation matters.

### 12.2 Profilers and Dynamic Instrumentation

Dynamic analysis also covers performance: sampling profilers (Linux `perf`, async-profiler) interrupt the process at intervals and attribute samples to stack frames — low overhead, statistical results. Instrumentation profilers (gprof, py-spy, coverage tools) modify or wrap code for precise counts at higher cost. Choosing between them is the classic overhead-vs-precision trade-off.

## 13. Analysis Economics: Cost, Precision, Recall

Static analyzers are evaluated on the same metrics as tests:

- **Precision (1 − false-positive rate)**: fraction of reported findings that are real bugs. Low precision destroys trust.
- **Recall**: fraction of real bugs found. High recall with low precision is useless.
- **Cost per true finding**: developer time spent triaging findings vs. bugs caught.

The industry consensus: a small number of high-precision, high-severity rules integrated into CI beats a comprehensive ruleset nobody reads. Organizations that measure analyzer precision and tune rules accordingly consistently outperform those that enable everything.

## 14. Practical Integration Checklist

A mature static/dynamic analysis program typically includes:

1. **Editor-time linting** for fast feedback (seconds).
2. **Pre-commit hooks** for fast, local checks.
3. **CI pipeline analysis**: linters, type checkers, SAST, complexity gates — minutes.
4. **Nightly deep analysis**: whole-program analyzers (Infer, CodeQL) — tens of minutes.
5. **Dynamic analysis in test runs**: sanitizers on fuzzing and integration suites; coverage-guided fuzzing as continuous security testing.
6. **Production observability**: RASP/IAST where warranted, plus runtime monitoring.
7. **Feedback loop**: track which analyzer findings were true/false; tune rules; suppress with justification and expiry dates.

## 15. Exercises

1. Pick a small open-source project. Run two linters and a type checker. For each finding, classify it as true positive, false positive, or style-only. Compute the precision of each tool.
2. Instrument a C program with ASan and deliberately introduce a heap buffer overflow. Describe the report ASan produces and how shadow memory detected it.
3. Design a taint analysis specification for a web app: enumerate sources, sinks, and sanitizers for SQL injection. Draw the source→sink graph for one vulnerable function.
4. Explain why a *must-analysis* (e.g., definite assignment) is more prone to false negatives than a *may-analysis* when the analysis is unsound. Which trade-off do production analyzers choose?
5. Compare SAST and DAST for detecting a second-order SQL injection (payload stored, later executed in a different request). Which catches it, and why?

## 16. Further Reading

- Cousot & Cousot, "Abstract Interpretation: A Unified Lattice Model for Static Analysis of Programs by Construction or Approximation of Fixpoints" (POPL 1977).
- Nielson, Nielson & Hankin, *Principles of Program Analysis* — the standard textbook.
- Chess & McGraw, "Static Analysis for Security" (IEEE Security & Privacy, 2004).
- *Sound and Complete* by Jamie Brandon — an accessible introduction to formal verification concepts underlying analyzers.
- OWASP Cheat Sheet Series on SAST/DAST deployment; NIST SAMATE static analysis tool exposition (STIX).

## 17. Compiler Warnings vs. Dedicated Analyzers

A distinction often blurred in practice: **compiler warnings** (GCC `-Wall`, Clang `-Weverything`, Rust's default lints) are shallow syntactic and local checks performed during compilation — they are fast, always available, and limited to single-function or single-file reasoning. **Dedicated analyzers** perform deeper interprocedural and cross-file analysis at the cost of build complexity. Both matter: compiler warnings catch trivially fixable issues (unused variables, sign comparisons, missing returns) at zero marginal cost and should never be suppressed wholesale; dedicated analyzers catch the deeper bugs.

A related tier is **linter/type-checker hybrids**: tools like `clang-tidy` attach analyzer-style checks to the compiler frontend, and Rust's borrow checker is effectively a sound static analyzer for memory and concurrency safety built into the language. The lesson generalizes: analysis embedded in the toolchain (compiler, runtime, package manager) achieves adoption that external tools cannot — which is why languages with strong static guarantees (Rust, Swift, TypeScript strict mode) increasingly absorb what used to be analyzer territory.

## 18. Dynamic Analysis in Production vs. Testing

A subtlety worth making explicit: dynamic analysis splits into **testing-time instrumentation** (sanitizers, profilers, coverage — run during development) and **production runtime protection** (RASP, WAF, runtime monitors — deployed with the application). The former is diagnostic: it finds bugs before release. The latter is defensive: it detects or blocks attacks in production. IAST blurs the line by instrumenting during test execution with production-like agents, giving high-fidelity results without production risk. Choosing the wrong tier is a common mistake — running sanitizers in production incurs prohibitive overhead, while relying solely on production monitoring discovers vulnerabilities only after exploitation begins.

## 19. The Analysis–Testing Feedback Loop

Static and dynamic analysis do not operate in isolation; they feed the testing process in both directions. Analyzer findings generate **regression tests**: every confirmed bug becomes a test case that would have caught it. Conversely, **coverage data feeds analysis prioritization**: analyzers focus effort on paths tests actually execute, and coverage gaps indicate where analysis effort or new tests are needed. Some modern systems close the loop automatically — Infer-style analysis on every diff, with confirmed findings promoted to blocking CI checks, and suppressed false positives tracked in a database with expiration dates so technical debt in the ruleset itself is managed like code debt.

## 20. A Word on Analysis of Non-Code Artifacts

The analysis techniques described extend beyond source code. **Infrastructure-as-code** analyzers (Checkov, tfsec, Terrascan) apply the same dataflow and pattern techniques to Terraform, CloudFormation, and Kubernetes manifests — finding public S3 buckets, missing encryption, overly permissive security groups. **Configuration analyzers** check deployed settings against hardening baselines (CIS benchmarks). **Dependency analyzers** (Dependabot, Snyk, OWASP Dependency-Check) treat package manifests as code, matching versions against vulnerability databases. The unifying principle: wherever there is a machine-readable artifact expressing system behavior, static analysis applies — and in modern systems, that increasingly means configuration and infrastructure rather than application code alone.

## 21. Exercises (continued)

6. Choose a real project and run `clang-tidy` (or the language equivalent) with an aggressive ruleset. Measure: total findings, findings fixed within a day, findings suppressed. Derive the tool's realized precision in your context and compare it to the published benchmarks you can find.
7. Write a minimal taint-tracking checker for a toy language of your choice: two statements (`x := read()` as source; `sink(x)` as sink) and one sanitizer (`x := sanitize(x)`). Implement it as a forward dataflow pass and test it on three programs — one safe, one vulnerable, one with a false-positive-prone join.
8. Instrument a small program with gcov or coverage.py and correlate uncovered lines with cyclomatic-complexity hotspots. Do the same functions tend to be both complex and uncovered? What does the correlation suggest about where defects hide?
