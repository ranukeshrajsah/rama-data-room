---
id: cc-06-cook-levin
title: "The Cook-Levin Theorem: SAT Is NP-Complete"
domain: "Computational Complexity"
subdomain: "NP-Completeness"
abstract: "This treatise proves the Cook-Levin theorem by encoding nondeterministic polynomial-time computation as Boolean satisfiability. It develops the tableau construction, verifies correctness, and explains why SAT is the canonical NP-complete problem."
keywords: ["Cook-Levin theorem", "SAT", "NP-complete", "nondeterministic computation", "Boolean formula", "tableau", "verification"]
agent: "agent_theory_expand"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.3"
status: "DRAFT COMPLETE"
sources: ["Cook (1971)", "Levin (1973)", "Sipser", "Arora and Barak"]
evidence_class: "mathematically_proven"
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/08_COMPUTATIONAL_COMPLEXITY/06_cook_levin.md
document_type: document
last_reviewed: 2026-11-25
---

# The Cook-Levin Theorem: SAT Is NP-Complete


## 1. The theorem

The Cook-Levin theorem states that Boolean satisfiability (SAT) is NP-complete. SAT asks whether a Boolean formula has an assignment of truth values to its variables that makes the formula true. The theorem is foundational because it shows that a simple logical problem captures all of NP.

This treatise gives a rigorous proof sketch, explains the tableau construction, and discusses variants such as 3-SAT.

## 2. SAT and NP membership

SAT is in NP because a satisfying assignment is a certificate that can be checked in polynomial time. Given a formula \(\phi\) and an assignment \(\sigma\), evaluate \(\phi\) under \(\sigma\); this takes time linear in the formula size.

To prove NP-hardness, we show that every language in NP reduces to SAT in polynomial time. Let \(L\in\mathrm{NP}\). Then there is a nondeterministic polynomial-time Turing machine \(M\) and polynomial \(p\) such that

\[
x\in L\iff M(x)\text{ has an accepting computation of length at most }p(|x|).
\]

We construct a Boolean formula \(\phi_x\) that is satisfiable if and only if \(M\) accepts \(x\).

## 3. The tableau construction

The computation of \(M\) on input \(x\) of length \(n\) can be represented as a tableau with rows indexed by time \(t=0,1,\ldots,p(n)\) and columns indexed by tape positions. Each cell contains a tape symbol or state-head information.

Introduce Boolean variables:

- \(T_{t,i,s}\): at time \(t\), tape cell \(i\) contains symbol \(s\);
- \(H_{t,i,q}\): at time \(t\), the head is at position \(i\) in state \(q\);
- \(A_{t,q}\): at time \(t\), the machine is in state \(q\).

The formula \(\phi_x\) is the conjunction of clauses enforcing:

1. Initial configuration: at time \(0\), the tape contains \(x\) followed by blanks, and the head is at the leftmost cell in the initial state.
2. Valid transitions: for each time \(t\), the configuration at \(t+1\) is obtained from the configuration at \(t\) by a legal transition of \(M\).
3. Unique head position: exactly one cell has the head at each time.
4. Unique state: exactly one state holds at each time.
5. Acceptance: at time \(p(n)\), the machine is in the accepting state.

Each condition is expressible by polynomially many clauses because the machine has finitely many states and transitions.

## 4. Correctness

If \(M\) accepts \(x\), the accepting computation yields a satisfying assignment to \(\phi_x\): set the variables according to the actual configuration at each time. Conversely, if \(\phi_x\) is satisfiable, the assignment describes a sequence of configurations satisfying the transition rules; by induction on \(t\), it corresponds to a valid computation of \(M\), and the acceptance clause ensures the computation accepts.

Thus \(x\in L\iff \phi_x\in\mathrm{SAT}\). The construction is polynomial in \(|x|\) because the tableau has \(p(n)\times O(p(n))\) cells and each cell has constant-size constraints. Therefore SAT is NP-hard, and since SAT is in NP, it is NP-complete.

## 5. From SAT to 3-SAT

3-SAT restricts clauses to exactly three literals. It remains NP-complete by a standard reduction: replace each long clause with a chain of auxiliary variables that preserve satisfiability. For example, a clause \((x_1\lor x_2\lor\cdots\lor x_k)\) is replaced by clauses involving auxiliary variables \(y_i\) such that the new formula is satisfiable iff the original is.

This reduction shows that even severely restricted Boolean satisfiability is NP-complete, making SAT a convenient starting point for proving other NP-completeness results.

## 6. Variants and extensions

The Cook-Levin theorem extends to many variants:

- Circuit satisfiability: given a Boolean circuit, is there an input making it output 1?
- Quantified Boolean formulas: with alternation, these characterize PSPACE and higher classes.
- Constraint satisfaction problems: graph coloring, clique, and scheduling can be encoded as SAT.

The theorem also underlies modern SAT solvers, which solve practical instances despite NP-completeness.

## 7. Practical implications

SAT is not just a theoretical complete problem; it is a practical tool. Many problems can be encoded as SAT and solved by efficient solvers. The Cook-Levin construction is rarely used directly because it produces large formulas, but the idea of encoding computation as constraints is fundamental.

SAT solvers use techniques such as conflict-driven clause learning, variable ordering, and preprocessing to handle industrial instances. Their success does not contradict NP-completeness because worst-case hardness does not preclude good average-case performance.

## 8. Limitations

Cook-Levin shows SAT is NP-complete in the worst case, not that every SAT instance is hard. It does not imply P≠NP; if P=NP, SAT would be in P. It also does not provide lower bounds for specific algorithms; those require finer complexity analysis.

## 9. Detailed tableau construction

The computation of \(M\) on input \(x\) of length \(n\) can be represented as a tableau with rows indexed by time \(t=0,1,\ldots,p(n)\) and columns indexed by tape positions. Each cell contains a tape symbol or state-head information.

Introduce Boolean variables:

- \(T_{t,i,s}\): at time \(t\), tape cell \(i\) contains symbol \(s\);
- \(H_{t,i,q}\): at time \(t\), the head is at position \(i\) in state \(q\);
- \(A_{t,q}\): at time \(t\), the machine is in state \(q\).

The formula \(\phi_x\) is the conjunction of clauses enforcing:

1. Initial configuration: at time \(0\), the tape contains \(x\) followed by blanks, and the head is at the leftmost cell in the initial state.
2. Valid transitions: for each time \(t\), the configuration at \(t+1\) is obtained from the configuration at \(t\) by a legal transition of \(M\).
3. Unique head position: exactly one cell has the head at each time.
4. Unique state: exactly one state holds at each time.
5. Acceptance: at time \(p(n)\), the machine is in the accepting state.

Each condition is expressible by polynomially many clauses because the machine has finitely many states and transitions.

## 10. Detailed correctness proof

If \(M\) accepts \(x\), the accepting computation yields a satisfying assignment to \(\phi_x\): set the variables according to the actual configuration at each time. Conversely, if \(\phi_x\) is satisfiable, the assignment describes a sequence of configurations satisfying the transition rules; by induction on \(t\), it corresponds to a valid computation of \(M\), and the acceptance clause ensures the computation accepts.

Thus \(x\in L\iff \phi_x\in\mathrm{SAT}\). The construction is polynomial in \(|x|\) because the tableau has \(p(n)\times O(p(n))\) cells and each cell has constant-size constraints. Therefore SAT is NP-hard, and since SAT is in NP, it is NP-complete.

## 11. From SAT to 3-SAT

3-SAT restricts clauses to exactly three literals. It remains NP-complete by a standard reduction: replace each long clause with a chain of auxiliary variables that preserve satisfiability.

For example, a clause \((x_1\lor x_2\lor\cdots\lor x_k)\) is replaced by clauses involving auxiliary variables \(y_i\) such that the new formula is satisfiable iff the original is. This reduction shows that even severely restricted Boolean satisfiability is NP-complete.

## 12. Variants and extensions

The Cook-Levin theorem extends to many variants:

- Circuit satisfiability: given a Boolean circuit, is there an input making it output 1?
- Quantified Boolean formulas: with alternation, these characterize PSPACE and higher classes.
- Constraint satisfaction problems: graph coloring, clique, and scheduling can be encoded as SAT.

The theorem also underlies modern SAT solvers, which solve practical instances despite NP-completeness.

## 13. Practical implications

SAT is not just a theoretical complete problem; it is a practical tool. Many problems can be encoded as SAT and solved by efficient solvers. The Cook-Levin construction is rarely used directly because it produces large formulas, but the idea of encoding computation as constraints is fundamental.

SAT solvers use techniques such as conflict-driven clause learning, variable ordering, and preprocessing to handle industrial instances. Their success does not contradict NP-completeness because worst-case hardness does not preclude good average-case performance.

## 14. Limitations

Cook-Levin shows SAT is NP-complete in the worst case, not that every SAT instance is hard. It does not imply P≠NP; if P=NP, SAT would be in P. It also does not provide lower bounds for specific algorithms; those require finer complexity analysis.

## 9. Summary

The Cook-Levin theorem proves SAT is NP-complete by encoding nondeterministic polynomial-time computation as a Boolean formula. The tableau construction enforces valid transitions and acceptance using polynomially many clauses. The theorem is the foundation of NP-completeness and underlies practical SAT solving, cryptography, and many hardness proofs.

## Appendix A: The tableau construction in detail

The Cook-Levin proof constructs a Boolean formula \(\phi_x\) that is satisfiable iff a nondeterministic TM \(M\) accepts input \(x\). The construction proceeds as follows:

1. **Time bound:** Since \(M\) runs in polynomial time \(p(n)\), any accepting computation has at most \(p(n)\) steps. We build a tableau with \(p(n)+1\) rows (time steps) and \(p(n)\) columns (tape cells).

2. **Variables:** For each cell \((i,j)\) and time \(t\), introduce variables \(Q_{t,i,j}\) representing "the machine is in state \(q\) at time \(t\), position \(i\), scanning symbol \(j\)." Also variables for tape contents and head position.

3. **Initial configuration:** Clauses enforce that at \(t=0\), the machine is in its start state, the head is at position 0, and the tape contains \(x\) followed by blanks.

4. **Transition correctness:** For each time \(t\) and each possible transition, clauses enforce that the configuration at \(t+1\) is a valid successor of the configuration at \(t\). This includes clauses for state transitions, symbol writing, and head movement.

5. **Acceptance:** Clauses require that at time \(p(n)\), the machine is in an accepting state.

The formula has \(O(p(n)^2)\) variables and \(O(p(n)^3)\) clauses, hence polynomial size. Satisfiability of \(\phi_x\) corresponds exactly to existence of an accepting computation of \(M\) on \(x\).

## Appendix B: From SAT to 3-SAT and beyond

The Cook-Levin theorem establishes SAT as NP-complete, but SAT is not the most convenient form for reductions. Standard transformations:

- **CNF conversion:** Convert arbitrary Boolean formulas to conjunctive normal form using distributivity and Tseitin's transformation (introduce auxiliary variables for subformulas to avoid exponential blowup).

- **3-SAT:** Restrict clauses to exactly three literals. Reduction from general SAT: replace each clause \((x_1\lor\cdots\lor x_k)\) with a chain of auxiliary variables \(y_i\) such that the new formula is satisfiable iff the original is. For example, \((x_1\lor x_2\lor x_3\lor x_4)\) becomes \((x_1\lor x_2\lor y_1)\land(\neg y_1\lor x_3\lor y_2)\land(\neg y_2\lor x_4)\).

- **Circuit SAT:** Given a Boolean circuit, is there an input making it output 1? This is essentially the tableau construction without the TM—circuits are already a computational model.

- **QBF (Quantified Boolean Formulas):** Add quantifiers \(\forall,\exists\) to formulas; this characterizes PSPACE and higher classes via alternating quantification.

Each restriction preserves NP-completeness while making the problem more structured for algorithms and reductions.

## Appendix C: Practical SAT solving

SAT is not just theoretical; it is a practical tool used in:

- **Hardware verification:** Model checking, equivalence checking, and property verification.
- **Software verification:** Bounded model checking, symbolic execution.
- **Cryptanalysis:** Attacking block ciphers, hash functions.
- **AI and planning:** Satisfiability planning, constraint solving.
- **Combinatorial optimization:** Encoding optimization problems as MaxSAT.

Modern SAT solvers (MiniSat, Glucose, CaDiCaL) use conflict-driven clause learning (CDCL), variable ordering heuristics, and preprocessing to solve industrial instances with millions of variables. Their success does not contradict NP-completeness: worst-case hardness does not preclude good average-case performance, and many practical instances are structured.

The Cook-Levin construction is rarely used directly because it produces large, unstructured formulas. Instead, problems are encoded into SAT using domain-specific techniques that preserve structure and enable efficient solving.

## Appendix D: Exercises

1. Describe the tableau construction for a simple NP language and identify the key clauses.
2. Prove that 3-SAT is NP-complete by reducing from general SAT.
3. Show that Circuit SAT is NP-complete and explain its relationship to the tableau construction.
4. Explain Tseitin's transformation and why it avoids exponential blowup in CNF conversion.
5. Describe how a SAT solver uses conflict-driven clause learning to solve practical instances.
6. Give an example of a practical problem encoded as SAT and explain the encoding.
7. Research one SAT solver (e.g., MiniSat, CaDiCaL) and describe its key techniques.

## Appendix E: A fully worked tableau — a two-state machine

To make the Cook–Levin construction concrete, consider the smallest nontrivial nondeterministic machine: a one-tape NTM \(M\) with states \(\{q_0, q_{\text{acc}}\}\), input alphabet \(\{0,1\}\), and the following transitions on a single input bit:

- In state \(q_0\) reading `0`: nondeterministically write `1` and stay in \(q_0`, **or** transition to \(q_{\text{acc}}\) and halt.
- In state \(q_0\) reading `1`: stay in \(q_0\) (deterministic loop).
- In state \(q_0\) reading blank: transition to \(q_{\text{acc}}\) and halt.

The language is trivially in P, but it illustrates every ingredient of the tableau. Take input \(x = 0\), so the tape initially holds `0` followed by blanks; bound the run to \(T = 3\) steps.

**Variables.** For each time \(t \in \{0,1,2,3\}\), head position \(j \in \{0,1,2\}\), state \(q\), and scanned symbol \(\sigma\), introduce a Boolean variable \(C_{t,j,q,\sigma}\) asserting "at time \(t\) the head is at cell \(j\) in state \(q\) reading \(\sigma\)". For each time \(t\), cell \(j\), and symbol \(\sigma\), introduce \(T_{t,j,\sigma}\) asserting "cell \(j\) contains \(\sigma\) at time \(t\)". Total variables: \(O(T \cdot |\text{tape}| \cdot |Q| \cdot |\Gamma|) = O(3 \cdot 3 \cdot 2 \cdot 3)\), clearly polynomial.

**Clauses.** The formula is a conjunction of constraint groups:

1. **Unique configuration.** For each \(t\), exactly one state/head/symbol triple holds: at-least-one clauses \((C_{t,0,q_0,0} \lor C_{t,0,q_0,1} \lor \cdots)\) and pairwise at-most-one clauses \(\neg C_{t,i,\cdot,\cdot} \lor \neg C_{t,j,\cdot,\cdot}\) for \(i \ne j\). Similarly exactly one symbol per cell: \(T_{t,j,0} \oplus T_{t,j,1} \oplus T_{t,j,\sqcup}\) exactly-one.
2. **Initial configuration.** Unit clauses fix \(t=0\): state \(q_0\), head at cell 0, tape `[0,\sqcup,\sqcup]\).
3. **Transition correctness.** For each \(t < T\) and each pair of consecutive configurations, clauses enforce that if \(C_{t,j,q,\sigma}\) and \(T_{t,j,\sigma}\) hold, then the next configuration's state, head position (\(j\), \(j\pm1\), or unchanged), and written symbol match *some* legal transition of \(M\). For our machine, e.g., the clause
   \[
   \neg C_{t,0,q_0,0} \lor \neg T_{t,0,0} \lor C_{t+1,1,q_0,1} \lor C_{t+1,1,q_{\text{acc}},0}
   \]
   expresses "reading `0` in \(q_0` either writes `1` and moves right, or accepts". Clauses of this form are generated for every local window of the tableau — this locality is why the formula stays polynomial.
4. **Acceptance.** A clause asserting some \(C_{t,j,q_{\text{acc}},\sigma}\) holds for \(t \le T\), plus a monotonicity constraint that once \(q_{\text{acc}}\) is entered the machine stays (or simply require acceptance by time \(T\)).

**Satisfiability iff acceptance.** If \(M\) accepts \(x\) within \(T\) steps, the actual computation tableau satisfies every constraint group: uniqueness holds because a real configuration is unique, transitions hold by definition, and acceptance holds by assumption. Conversely, any satisfying assignment must, by the uniqueness and transition clauses, describe a sequence of legal configurations starting from the initial one — induction on \(t\) shows each row is a legal successor of the previous — and the acceptance clause forces some row to be accepting. Hence SAT of the formula is equivalent to \(M\) accepting \(x\).

Two features deserve emphasis. First, nondeterminism requires no special handling: the transition clause is a *disjunction* over all legal successors, so a satisfying assignment "chooses" the accepting branch — this is exactly how existential guessing is encoded as satisfiability. Second, the construction is uniform: a polynomial-time algorithm, given \(M\) and \(x\), emits the formula; the tableau size is \(O(T \cdot s \cdot |Q| \cdot |\Gamma|)\) for time bound \(T\) and tape bound \(s\), both polynomial for NP machines.

## Appendix F: The SAT variant landscape

Cook–Levin's theorem anchors an entire ecosystem of NP-complete problems, each useful for different proof styles and solver technologies.

| Variant | Definition | Typical use |
|---|---|---|
| **SAT** | Arbitrary Boolean formula satisfiable | The canonical NP-complete problem; Cook–Levin's direct output. |
| **3-SAT** | CNF with ≤3 literals per clause | Most common NP-completeness starting point; clause splitting from SAT is textbook. |
| **k-SAT, k ≥ 3** | Exactly/at-most \(k\) literals per clause | 1-SAT and 2-SAT are in P (unit propagation / implication graph); the phase transition for random \(k\)-SAT sits near clause/variable ratio \(\approx 4.27\) for \(k=3\). |
| **NAE-3-SAT** | Not-all-equal 3-SAT: each clause forbids all-equal truth values | Useful for symmetry-free hardness proofs; Schaefer's dichotomy theorem classifies which Boolean constraint languages give tractable vs NP-complete satisfiability. |
| **Horn-SAT / dual-Horn** | Clauses with ≤1 positive (or ≤1 negative) literal | In P — solvable by unit propagation in linear time. Important contrast case. |
| **XOR-SAT** | Clauses that are parity constraints | In P via Gaussian elimination over \(\mathbb{F}_2\). |
| **Circuit SAT** | Does a Boolean circuit output 1 on some input? | The most natural NP-complete problem for the tableau view; every poly-time computation is a polynomial-size circuit (P/poly nonuniformity caveat aside). |
| **QSAT / TQBF** | Quantified Boolean formula true? | PSPACE-complete — the existential/universal generalization. |

**Encoding practice.** Real-world NP problems rarely arrive as SAT; they are *encoded*. The encoding determines solver performance more than the problem does. Three principles recur: (1) **variable-per-decision** — one Boolean per discrete choice (vertex selected, clause satisfied-by-literal-\(i\)); (2) **constraint-per-local-rule** — each problem constraint becomes a small set of clauses, using auxiliary variables (Tseitin variables) to keep clauses short without exponential blowup; (3) **symmetry breaking** — fix lexicographically smallest solutions or order automorphic choices, since SAT solvers waste exponential time on symmetric branches. Industrial SAT competitions and CP-SAT-style lazy-clause generation both descend from these ideas.

**A note on what NP-completeness does and does not imply for solvers.** NP-completeness is a worst-case statement over all instances. It does not predict that a given solver will fail on a given instance, nor that random instances are hard — indeed random 3-SAT near the phase transition is empirically hard for DPLL-style solvers, while structured industrial instances (verification, planning) are often solved quickly by CDCL solvers exploiting propagation structure. The practical takeaway: NP-completeness justifies investing in heuristics, preprocessing, and problem-specific encodings rather than expecting a polynomial algorithm to exist — unless P=NP.
