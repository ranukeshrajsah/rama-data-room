---
id: cc-03-space-exptime
title: "Space Complexity, PSPACE, EXPTIME, and Beyond"
domain: "Computational Complexity"
subdomain: "Space Complexity"
abstract: "This treatise defines space-bounded computation, develops L, NL, PSPACE, EXPSPACE, and EXPTIME, analyzes Savitch's theorem and Immerman-Szelepcsényi, and explains how space bounds interact with time and nondeterminism."
keywords: ["space complexity", "PSPACE", "EXPSPACE", "EXPTIME", "Savitch", "Immerman-Szelepcsényi", "linear space", "polynomial space"]
agent: "agent_theory_expand"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.3"
status: "DRAFT COMPLETE"
sources: ["Sipser", "Papadimitriou", "Arora and Barak"]
evidence_class: "mathematically_proven"
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/08_COMPUTATIONAL_COMPLEXITY/03_space_exptime.md
document_type: document
last_reviewed: 2026-11-25
---

# Space Complexity, PSPACE, EXPTIME, and Beyond

## 1. Space as a resource

Time complexity measures how many steps a computation takes; space complexity measures how much memory it uses. Space is often more constrained than time because memory is finite and expensive, but space-bounded computation can still be very powerful. Polynomial space includes problems requiring large but feasible memory, while exponential space includes problems requiring memory exponential in input length.

This treatise develops space classes, their relationships to time classes, and key theorems such as Savitch's theorem and the Immerman-Szelepcsényi theorem.

## 2. Definitions

For a function \(s(n)\), \(\mathrm{DSPACE}(s(n))\) is the class of languages decided by deterministic Turing machines using \(O(s(n))\) tape cells. \(\mathrm{NSPACE}(s(n))\) is the nondeterministic analogue. The classes

\[
\mathrm L=\mathrm{DSPACE}(\log n),\qquad
\mathrm{NL}=\mathrm{NSPACE}(\log n),
\]

are logarithmic space classes. \(\mathrm{PSPACE}=\bigcup_k\mathrm{DSPACE}(n^k)\) is polynomial space; \(\mathrm{NPSPACE}\) is nondeterministic polynomial space. \(\mathrm{EXPSPACE}=\bigcup_k\mathrm{DSPACE}(2^{n^k})\).

Time classes include \(\mathrm P\), \(\mathrm{NP}\), \(\mathrm{EXP}=\bigcup_k\mathrm{DTIME}(2^{n^k})\), and \(\mathrm{NEXP}\).

## 3. Relationships between space and time

A machine using \(S(n)\) space can run for at most exponential time before repeating a configuration, so

\[
\mathrm{DSPACE}(S(n))\subseteq\mathrm{DTIME}(2^{O(S(n))})
\]

for reasonable space bounds. Conversely, a machine running in time \(T(n)\) uses at most \(T(n)+1\) tape cells, so

\[
\mathrm{DTIME}(T(n))\subseteq\mathrm{DSPACE}(T(n)).
\]

These inclusions yield

\[
\mathrm P\subseteq\mathrm{PSPACE}\subseteq\mathrm{EXP},
\]

and

\[
\mathrm{NP}\subseteq\mathrm{PSPACE}\subseteq\mathrm{EXPSPACE}.
\]

Whether these inclusions are strict is mostly open.

## 4. Savitch's theorem

Savitch's theorem states that nondeterministic space can be simulated deterministically with quadratic space:

\[
\mathrm{NSPACE}(S(n))\subseteq\mathrm{DSPACE}(S(n)^2)
\]

for space-constructible \(S(n)\ge\log n\). The proof uses a reachability algorithm that recursively checks whether a configuration can reach another within \(t\) steps by splitting the computation in half. This uses only \(O(S(n)\log t)\) space, which for polynomial space becomes polynomial.

A corollary is \(\mathrm{PSPACE}=\mathrm{NPSPACE}\): nondeterministic polynomial space equals deterministic polynomial space. This is a rare collapse result and contrasts with the unknown relationship between P and NP.

## 5. Immerman-Szelepcsényi theorem

The Immerman-Szelepcsényi theorem states that nondeterministic space classes are closed under complement:

\[
\mathrm{NSPACE}(S(n))=\mathrm{coNSPACE}(S(n))
\]

for space-constructible \(S(n)\ge\log n\). In particular, \(\mathrm{NL}=\mathrm{coNL}\). The proof uses inductive counting to determine whether a configuration is reachable without explicitly counting all reachable configurations.

This theorem is analogous to NL=coNL but does not imply NP=coNP because polynomial time is not polynomial space.

## 6. PSPACE-complete problems

PSPACE is a rich class containing quantified Boolean formulas, planning problems, and games with polynomially bounded configurations. TQBF (true quantified Boolean formula) is PSPACE-complete: it asks whether a formula with alternating quantifiers is true. Games such as generalized geography are PSPACE-complete.

PSPACE-complete problems are believed harder than NP-complete problems because they may require polynomial space and exponential time in the worst case. However, it is not known whether NP is strictly contained in PSPACE.

## 7. EXPTIME and EXPSPACE

EXPTIME contains problems solvable in deterministic exponential time. EXPSPACE contains problems solvable in deterministic exponential space. Because a machine using exponential space can run for doubly exponential time before repeating configurations,

\[
\mathrm{EXPSPACE}\subseteq\mathrm{2EXPTIME},
\]

but the exact relationship is subtle. EXPTIME is contained in EXPSPACE because exponential time uses at most exponential space.

## 8. Logspace and completeness

Logspace computation is highly restricted: the machine has a read-only input tape and a work tape of \(O(\log n)\) cells. Many basic graph problems are in L, but reachability is NL-complete and not known to be in L. Whether \(\mathrm L=\mathrm{NL}\) is a major open problem.

Space complexity has complete problems under logspace reductions, such as directed reachability for NL and circuit value for P-complete problems.

## 9. Practical implications

Space-bounded computation models memory constraints. Logspace algorithms are memory-efficient but may be slow. PSPACE algorithms may use large memory but are still decidable. EXPSPACE algorithms are usually infeasible for large inputs.

In practice, space bounds often matter more than time because memory is scarce. Streaming algorithms use sublinear space; external memory algorithms use disk to extend memory.

## 10. Limitations

Space complexity does not capture parallelism or communication. A problem may be in PSPACE but parallelizable, or in L but slow. Fine-grained complexity studies exact time within space classes, and circuit complexity studies non-uniform space.

## 11. Detailed space classes

### 11.1 Logarithmic space

\(\mathrm L=\mathrm{DSPACE}(\log n)\) is deterministic logarithmic space. Machines in L have a read-only input tape and a work tape of \(O(\log n)\) cells. They can store only a constant number of pointers or counters.

Many basic problems are in L, such as checking whether a string is a palindrome or whether a graph is connected using a pointer-based algorithm. However, reachability is NL-complete and not known to be in L.

### 11.2 Nondeterministic logarithmic space

\(\mathrm{NL}=\mathrm{NSPACE}(\log n)\) is nondeterministic logarithmic space. NL contains reachability in directed graphs and is closed under complement by Immerman-Szelepcsényi. Whether L=NL is a major open problem.

### 11.3 Polynomial space

\(\mathrm{PSPACE}=\bigcup_k\mathrm{DSPACE}(n^k)\) is polynomial space. It contains problems requiring polynomial memory, such as TQBF and planning problems. PSPACE is closed under complement because deterministic space is closed under complement.

### 11.4 Exponential space

\(\mathrm{EXPSPACE}=\bigcup_k\mathrm{DSPACE}(2^{n^k})\) is exponential space. It contains problems requiring exponential memory, such as certain games with exponential state spaces.

## 12. Detailed relationships

### 12.1 Space versus time

A machine using \(S(n)\) space can run for at most exponential time before repeating a configuration, so

\[
\mathrm{DSPACE}(S(n))\subseteq\mathrm{DTIME}(2^{O(S(n))}).
\]

Conversely, a machine running in time \(T(n)\) uses at most \(T(n)+1\) tape cells, so

\[
\mathrm{DTIME}(T(n))\subseteq\mathrm{DSPACE}(T(n)).
\]

These inclusions yield \(\mathrm P\subseteq\mathrm{PSPACE}\subseteq\mathrm{EXP}\).

### 12.2 Savitch's theorem

Savitch's theorem states that nondeterministic space can be simulated deterministically with quadratic space:

\[
\mathrm{NSPACE}(S(n))\subseteq\mathrm{DSPACE}(S(n)^2).
\]

The proof uses a recursive reachability algorithm that splits computations in half. This shows that nondeterministic polynomial space equals deterministic polynomial space.

### 12.3 Immerman-Szelepcsényi theorem

The Immerman-Szelepcsényi theorem states that nondeterministic space classes are closed under complement:

\[
\mathrm{NSPACE}(S(n))=\mathrm{coNSPACE}(S(n)).
\]

In particular, \(\mathrm{NL}=\mathrm{coNL}\). This contrasts with NP, where it is unknown whether NP=coNP.

## 13. Detailed examples of space-bounded problems

### 13.1 Reachability

Directed reachability asks whether there is a path from one vertex to another in a directed graph. It is NL-complete and can be solved in logarithmic space with nondeterminism by guessing a path. Whether it is in L is open.

### 13.2 TQBF

TQBF asks whether a quantified Boolean formula is true. It is PSPACE-complete and can be solved in polynomial space by recursively evaluating quantifiers.

### 13.3 Planning

Planning problems ask whether a sequence of actions can achieve a goal. Some are PSPACE-complete because they may require exploring exponentially many states.

## 14. Practical implications

Space-bounded computation models memory constraints. Logspace algorithms are memory-efficient but may be slow. PSPACE algorithms may use large memory but are still decidable. EXPSPACE algorithms are usually infeasible for large inputs.

In practice, space bounds often matter more than time because memory is scarce. Streaming algorithms use sublinear space; external memory algorithms use disk to extend memory.

## 15. Limitations

Space complexity does not capture parallelism or communication. A problem may be in PSPACE but parallelizable, or in L but slow. Fine-grained complexity studies exact time within space classes, and circuit complexity studies non-uniform space.

## 16. Detailed space classes

### 16.1 Logarithmic space

\(\mathrm L=\mathrm{DSPACE}(\log n)\) is deterministic logarithmic space. Machines in L have a read-only input tape and a work tape of \(O(\log n)\) cells. They can store only a constant number of pointers or counters.

Many basic problems are in L, such as checking whether a string is a palindrome or whether a graph is connected using a pointer-based algorithm. However, reachability is NL-complete and not known to be in L.

### 16.2 Nondeterministic logarithmic space

\(\mathrm{NL}=\mathrm{NSPACE}(\log n)\) is nondeterministic logarithmic space. NL contains reachability in directed graphs and is closed under complement by Immerman-Szelepcsényi. Whether L=NL is a major open problem.

### 16.3 Polynomial space

\(\mathrm{PSPACE}=\bigcup_k\mathrm{DSPACE}(n^k)\) is polynomial space. It contains problems requiring polynomial memory, such as TQBF and planning problems. PSPACE is closed under complement because deterministic space is closed under complement.

### 16.4 Exponential space

\(\mathrm{EXPSPACE}=\bigcup_k\mathrm{DSPACE}(2^{n^k})\) is exponential space. It contains problems requiring exponential memory, such as certain games with exponential state spaces.

## 17. Detailed relationships

### 17.1 Space versus time

A machine using \(S(n)\) space can run for at most exponential time before repeating a configuration, so

\[
\mathrm{DSPACE}(S(n))\subseteq\mathrm{DTIME}(2^{O(S(n))}).
\]

Conversely, a machine running in time \(T(n)\) uses at most \(T(n)+1\) tape cells, so

\[
\mathrm{DTIME}(T(n))\subseteq\mathrm{DSPACE}(T(n)).
\]

These inclusions yield \(\mathrm P\subseteq\mathrm{PSPACE}\subseteq\mathrm{EXP}\).

### 17.2 Savitch's theorem

Savitch's theorem states that nondeterministic space can be simulated deterministically with quadratic space:

\[
\mathrm{NSPACE}(S(n))\subseteq\mathrm{DSPACE}(S(n)^2).
\]

The proof uses a recursive reachability algorithm that splits computations in half. This shows that nondeterministic polynomial space equals deterministic polynomial space.

### 17.3 Immerman-Szelepcsényi theorem

The Immerman-Szelepcsényi theorem states that nondeterministic space classes are closed under complement:

\[
\mathrm{NSPACE}(S(n))=\mathrm{coNSPACE}(S(n)).
\]

In particular, \(\mathrm{NL}=\mathrm{coNL}\). This contrasts with NP, where it is unknown whether NP=coNP.

## 18. Detailed examples of space-bounded problems

### 18.1 Reachability

Directed reachability asks whether there is a path from one vertex to another in a directed graph. It is NL-complete and can be solved in logarithmic space with nondeterminism by guessing a path. Whether it is in L is open.

### 18.2 TQBF

TQBF asks whether a quantified Boolean formula is true. It is PSPACE-complete and can be solved in polynomial space by recursively evaluating quantifiers.

### 18.3 Planning

Planning problems ask whether a sequence of actions can achieve a goal. Some are PSPACE-complete because they may require exploring exponentially many states.

## 19. Practical implications

Space-bounded computation models memory constraints. Logspace algorithms are memory-efficient but may be slow. PSPACE algorithms may use large memory but are still decidable. EXPSPACE algorithms are usually infeasible for large inputs.

In practice, space bounds often matter more than time because memory is scarce. Streaming algorithms use sublinear space; external memory algorithms use disk to extend memory.

## 20. Limitations

Space complexity does not capture parallelism or communication. A problem may be in PSPACE but parallelizable, or in L but slow. Fine-grained complexity studies exact time within space classes, and circuit complexity studies non-uniform space.

## 11. Summary

Space complexity classes organize problems by memory usage. L and NL are logarithmic; PSPACE is polynomial; EXPSPACE is exponential. Savitch's theorem collapses nondeterministic polynomial space to deterministic polynomial space, and Immerman-Szelepcsényi shows nondeterministic space is closed under complement. PSPACE contains quantified Boolean formulas and games; EXPTIME and EXPSPACE contain exponentially bounded computation. Space bounds interact with time bounds in ways that remain central to complexity theory.

## Appendix A: Space classes and their relationships

The space hierarchy mirrors time but with different collapse properties:

- **L** (deterministic logspace): problems solvable using \(O(\log n)\) tape. Contains circuit evaluation, directed reachability variants, and many "local" problems.
- **NL** (nondeterministic logspace): problems solvable with \(O(\log n)\) nondeterministic space. Contains directed reachability (STCON), 2-SAT, and graph accessibility. Whether NL=L is open.
- **PSPACE** (polynomial space): problems solvable in polynomial space. Equals NPSPACE by Savitch. Contains TQBF, generalized geography, and many games. PSPACE-complete problems are "exponentially hard" in time but use only polynomial space.
- **EXPSPACE**: problems solvable in \(2^{\mathrm{poly}(n)}\) space. Contains succinct versions of PSPACE problems and games with exponential state spaces.

The space hierarchy theorem gives strict inclusions: \(\mathrm{DSPACE}(s_1)\subsetneq\mathrm{DSPACE}(s_2)\) for \(s_1=o(s_2)\) with space-constructible bounds. This yields \(\mathrm{L}\subsetneq\mathrm{PSPACE}\subsetneq\mathrm{EXPSPACE}\), and similarly for nondeterministic space.

## Appendix B: Savitch's theorem and its consequences

Savitch's theorem states \(\mathrm{NSPACE}(s(n))\subseteq\mathrm{DSPACE}(s(n)^2)\) for \(s(n)\ge\log n\). The proof uses a recursive reachability algorithm on configurations:

To decide if configuration \(C_0\) can reach \(C_f\) in at most \(t\) steps within space \(s(n)\):

1. If \(t=0\), check if \(C_0=C_f\).
2. If \(t>0\), guess a midpoint configuration \(C_m\) reachable in \(t/2\) steps, then recursively check \(C_0\to C_m\) and \(C_m\to C_f\) in \(t/2\) steps each.

The recursion depth is \(O(\log t)\), and each level stores one configuration of size \(O(s(n))\). Since \(t\le 2^{O(s(n))}\) for space-bounded machines, the space used is \(O(s(n)^2)\).

Consequences:
- \(\mathrm{NL}\subseteq\mathrm{L}^2\) (quadratic logspace).
- \(\mathrm{PSPACE}=\mathrm{NPSPACE}\) because polynomial space is closed under squaring.
- Nondeterminism does not help for polynomial space, unlike for polynomial time.

## Appendix C: Immerman–Szelepcsényi and space closure

The Immerman–Szelepcsényi theorem states that nondeterministic space classes are closed under complement:

\[
\mathrm{NSPACE}(S(n)) = \mathrm{coNSPACE}(S(n))
\]

for space-constructible \(S(n)\ge\log n\). The proof is an inductive counting argument: to determine if a configuration is *not* reachable, count how many configurations are reachable and compare to the total. This requires only \(O(S(n))\) space.

This is a striking result because it contrasts with time classes: NP may or may not equal coNP (open), but NL definitely equals coNL. It also implies \(\mathrm{PSPACE}=\mathrm{coPSPACE}\) trivially, and gives \(\mathrm{NL}=\mathrm{coNL}\) unconditionally.

The theorem was proved independently by Immerman and Szelepcsényi in 1987–88 and was a major surprise because complement closure is rare for nondeterministic classes.

## Appendix D: Exercises

1. Prove that \(\mathrm{PSPACE}=\mathrm{NPSPACE}\) using Savitch's theorem.
2. Show that TQBF is PSPACE-complete by reducing from polynomial-space TM acceptance.
3. Explain why directed reachability is in NL but whether it is in L is open.
4. Prove the space hierarchy theorem for \(\mathrm{DSPACE}(n)\subsetneq\mathrm{DSPACE}(n^2)\).
5. Describe how Immerman–Szelepcsényi proves NL=coNL and identify where the counting argument is used.
6. Give an example of an EXPSPACE-complete problem and explain why it requires exponential space.
7. Research one space-bounded complexity result (e.g., the SL=L conjecture or Savitch's original proof) and describe its significance.

## Appendix E: Worked example — why TQBF is PSPACE-complete

The canonical PSPACE-complete problem is TQBF: given a fully quantified Boolean formula
\[
\Phi = Q_1 x_1\, Q_2 x_2 \cdots Q_n x_n\; \varphi(x_1,\dots,x_n),
\]
where each \(Q_i \in \{\exists, \forall\}\) and \(\varphi\) is an unquantified Boolean formula, decide whether \(\Phi\) is true.

**Membership in PSPACE.** Evaluate \(\Phi\) by recursion on the quantifier prefix. To evaluate \(\exists x_i\,\psi\), recursively evaluate \(\psi\) with \(x_i = 0\) and with \(x_i = 1\), and accept if either returns true; to evaluate \(\forall x_i\,\psi\), accept only if both return true. At the leaves, evaluate the quantifier-free \(\varphi\) under the current partial assignment. The recursion depth is at most \(n\), and each frame stores only a constant amount of state plus the current assignment — total space \(O(n)\), polynomial in the input size. Crucially, the algorithm does *not* enumerate all \(2^n\) assignments simultaneously in time; it does so implicitly through recursion, reusing space, which is exactly why the problem is exponential-time but polynomial-space.

**PSPACE-hardness.** Let \(M\) be a deterministic TM using space \(p(n)\) on input \(x\), and let \(t = 2^{O(p(n))}\) bound its running time (any machine using \(s\) cells can run at most \(2^{O(s)}\) steps before repeating a configuration — configurations number at most \(|\Gamma|^{s} \cdot s \cdot |Q|\)). Introduce Boolean variables \(C_{i,q,\sigma}\) meaning "at time \(i\), the machine is in state \(q\) scanning symbol \(\sigma\)", plus tape-content variables \(T_{i,j,\sigma}\) for cell \(j\) at time \(i\). Write a quantified formula asserting: (a) the initial configuration encodes \(x\) on the tape; (b) each step obeys \(M\)'s transition function — a local constraint checkable by a polynomial-size circuit, hence expressible as a quantifier-free formula; (c) an accepting state is reached at some time \(i \le t\). The existential quantifiers range over the computation tableau entries; universal quantifiers enforce correctness of the transition relation. Since \(t\) and the tableau size are exponential in \(n\) but the *formula* has only polynomially many variables per time step... in fact the standard construction encodes time succinctly so the resulting formula has polynomial size when the machine's space is polynomial. Every PSPACE language reduces to TQBF in polynomial time, establishing completeness.

**Why this is the space analogue of Cook–Levin.** Cook–Levin turns NP computations into satisfiability of polynomial-size formulas (existential tableau). TQBF generalizes by allowing universal quantification, which is precisely what simulating arbitrary polynomial-space computation requires: the machine's nondeterministic-free but space-bounded exploration becomes quantified branching over configurations.

## Appendix F: Space analysis pitfalls

Counting space is subtler than counting time, and several errors recur.

**Pitfall 1: conflating input size with working space.** Read-only input tapes are conventionally not counted in the space bound, or are counted separately. A logspace algorithm may still read all \(n\) input bits — it just cannot store more than \(O(\log n)\) cells. This is why graph reachability on a read-only adjacency matrix fits in logspace: the machine re-scans the input for each edge rather than storing the graph.

**Pitfall 2: forgetting the configuration graph.** Any machine using space \(s(n)\) has at most \(2^{O(s(n))}\) distinct configurations (state, head position, tape contents). Once a configuration repeats, the machine loops forever. This yields the fundamental bound: time \(\le 2^{O(s(n))}\), and is the engine behind both the space hierarchy theorem (diagonalize over configurations) and PSPACE = languages decidable in polynomial space = those decidable in exponential time by brute-force configuration enumeration.

**Pitfall 3: assuming Savitch applies below \(\log n\).** Savitch's theorem requires \(s(n) \ge \log n\) (space-constructible), because the recursion stores midpoint configurations of size \(s(n)\); for sublogarithmic bounds the statement needs refinement and fails in its naive form. Similarly, the Immerman–Szelepcsényi theorem holds for space-constructible \(s(n) \ge \log n\).

**Pitfall 4: believing nondeterminism "costs" space.** An NP machine's nondeterministic branches each use polynomial space in the tableau sense, but nondeterministic *space* is measured per-branch: \(\mathrm{NSPACE}(s)\) allows each branch its own \(s\) cells. Savitch exploits this by guessing only a midpoint and reusing space recursively — the branches never coexist.

**Pitfall 5: thinking PSPACE-complete means "exponential time."** PSPACE problems *may* require exponential time (TQBF does, under standard assumptions), but the defining resource is space. A problem can be in PSPACE and solvable in polynomial time (all of P is), or in PSPACE \(\setminus\) P if P \(\ne\) PSPACE — which is itself open. Similarly EXPSPACE is strictly larger than PSPACE by the space hierarchy theorem, unconditionally.

## Appendix G: Space-bounded classes at a glance

For quick reference, the standard space classes and their relationships:

| Class | Definition | Canonical complete problem | Key theorem |
|---|---|---|---|
| L | \(O(\log n)\) deterministic space | CVP (undirected connectivity) | L ⊆ NL; L vs NL open |
| NL | \(O(\log n)\) nondeterministic space | Directed s-t reachability | NL = coNL (Immerman–Szelepcsényi) |
| P | polynomial time | Circuit Value | P ⊆ PSPACE |
| PSPACE | polynomial space | TQBF | PSPACE = NPSPACE (Savitch) |
| EXPSPACE | \(2^{\text{poly}(n)}\) space | Bounded-acceptance TM | PSPACE ⊊ EXPSPACE (space hierarchy) |
| EXPTIME | \(2^{\text{poly}(n)}\) time | Exponential-time TM acceptance | P ⊊ EXPTIME (time hierarchy) |

The logspace class L deserves a note: undirected s-t connectivity (SL) is in L via Reingold's 2005 result using expander-graph-based random walks derandomized to logspace — a landmark result that resolved a decades-old question and gave a deterministic logspace algorithm for a problem complete for randomized logspace (RL). Directed connectivity remains NL-complete and is not known to be in L, mirroring the P vs NP gap at logarithmic scale.
