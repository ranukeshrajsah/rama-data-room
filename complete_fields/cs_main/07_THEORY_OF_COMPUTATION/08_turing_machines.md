---
id: toc-08-turing-machines
title: "Turing Machines: The Canonical Model of Computation"
domain: "Theory of Computation"
subdomain: "Computability"
abstract: "This treatise defines Turing machines, configurations, acceptance and decidability, variants and simulations, universal computation, and the Church-Turing thesis. It explains how Turing machines formalize effective computation and why they are the standard model for computability and complexity."
keywords: ["Turing machine", "TM", "tape", "configuration", "decidable", "recursively enumerable", "universal Turing machine", "Church-Turing thesis"]
agent: "agent_theory_expand"
created: "2026-11-24"
updated: "2026-11-24"
version: "0.2"
status: "DRAFT COMPLETE"
sources: ["Turing, 'On computable numbers, with an application to the Entscheidungsproblem' (1936)", "Sipser", "Cutland, Computability"]
evidence_class: "mathematically_proven"
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/07_THEORY_OF_COMPUTATION/08_turing_machines.md
document_type: document
last_reviewed: 2026-11-24
---

# Turing Machines: The Canonical Model of Computation






## 1. The need for a formal model

Before Turing machines, computation was described informally through algorithms, procedures, and effective methods. Different mathematicians proposed models—lambda calculus, combinatory logic, recursive functions, Post systems, and Markov algorithms—and it became necessary to know whether they all captured the same notion of computability. Turing machines provide a concrete, mechanically checkable model that does so.

A Turing machine is a finite control coupled to an unbounded tape. It can read and write symbols, move the head, and change state according to a finite transition table. Despite its simplicity, it can simulate any effective procedure and, with a universal machine, simulate any other Turing machine.

## 2. Formal definition

A deterministic Turing machine is a tuple

\[
M=(Q,\Sigma,\Gamma,\delta,q_0,q_{\mathrm{acc}},q_{\mathrm{rej}}),
\]

where:

- \(Q\) is a finite set of states;
- \(\Sigma\) is the input alphabet;
- \(\Gamma\) is the tape alphabet with \(\Sigma\subseteq\Gamma\);
- \(\delta:Q\times\Gamma\to Q\times\Gamma\times\{L,R\}\) is a partial transition function;
- \(q_0\in Q\) is the initial state;
- \(q_{\mathrm{acc}}\) and \(q_{\mathrm{rej}}\) are halting states.

The blank symbol \(\sqcup\in\Gamma\setminus\Sigma\) fills unused tape cells. The input is initially written on the tape surrounded by blanks; all other cells contain blanks.

A configuration records the current state, head position, and tape contents. Because the tape is infinite but only finitely many cells are nonblank, a configuration can be represented as a finite string. A computation is a sequence of configurations obtained by applying \(\delta\). The machine halts when it enters \(q_{\mathrm{acc}}\) or \(q_{\mathrm{rej}}\). If it never halts, the computation diverges.

## 3. Language recognition and decidability

A Turing machine recognizes a language \(L\subseteq\Sigma^*\) if it accepts every \(w\in L\) and rejects every \(w\notin L\). This is a decision procedure: the machine halts on every input and gives a definite answer.

A language is decidable, or recursive, if some Turing machine decides it. A language is recursively enumerable, or recognizable, if some Turing machine accepts exactly its members but may diverge on nonmembers. Every decidable language is recursively enumerable, but the converse fails.

The distinction is fundamental. Decidable languages have algorithms that always terminate; recursively enumerable languages have semidecision procedures that may search forever for a witness of membership.

## 4. Variants and simulations

Many variants of Turing machines are equivalent in power:

- one-tape versus multi-tape machines;
- single head versus multiple heads;
- two-way versus one-way infinite tape;
- deterministic versus nondeterministic machines;
- machines with stay actions or different halting conventions.

A multi-tape machine can simulate a one-tape machine by interleaving tape tracks with separators. A nondeterministic machine can be simulated deterministically by breadth-first search over configurations, though this may require unbounded time and space. These simulations preserve computability but not necessarily time or space complexity.

## 5. Universal Turing machines

A universal Turing machine \(U\) takes as input a description \(\langle M\rangle\) of another Turing machine and an input string \(w\), and simulates \(M\) on \(w\). Formally,

\[
U(\langle M\rangle,w)=M(w).
\]

The description \(\langle M\rangle\) must encode the finite transition table in a finite alphabet. The universal machine reads this description, stores it on its tape, and interprets each transition of \(M\) step by step. Because the tape is unbounded, it can store arbitrary configurations of \(M\).

Universality is the mathematical basis of stored-program computers. A general-purpose computer is a physical implementation of a universal Turing machine: it stores instructions and data in memory and interprets them uniformly. The Church-Turing thesis asserts that every effectively computable function can be computed by a Turing machine, equivalently by a universal machine.

## 6. Computable functions

A function \(f:\Sigma^*\to\Sigma^*\) is computable if some Turing machine, on input \(w\), halts with \(f(w)\) on its tape. Partial computable functions may diverge on some inputs. Total computable functions halt on all inputs.

The class of computable functions includes arithmetic operations, parsing, compilation, and all algorithms implemented on physical computers. It excludes functions defined by unbounded search that may not terminate, functions depending on oracles, and functions proved noncomputable by diagonalization.

## 7. Encoding and the arithmetical hierarchy

Turing machines require finite descriptions. A countable encoding maps each machine to a string over a fixed alphabet. This encoding makes it possible for a machine to inspect its own description or the description of another machine. Self-reference leads to undecidable problems such as the halting problem.

The halting problem asks whether a Turing machine \(M\) halts on input \(w\). The set

\[
K=\{\langle M,w\rangle\mid M\text{ halts on }w\}
\]

is recursively enumerable but not decidable. The proof uses diagonalization: assume a decider \(H\) exists; construct a machine \(D\) that on input \(\langle M\rangle\) simulates \(M\) on its own description and does the opposite of what \(H\) predicts. Running \(D\) on \(\langle D\rangle\) produces a contradiction.

## 8. Decidability examples

Many formal problems are decidable:

- whether a DFA accepts a given string;
- whether a CFG generates a given string;
- whether a Turing machine halts on a fixed input within a bounded number of steps;
- whether a finite automaton's language is empty;
- whether two DFAs are equivalent.

Many others are undecidable:

- the halting problem;
- whether a TM accepts all strings;
- whether two TMs compute the same function;
- whether a TM ever writes a particular symbol;
- the word problem for arbitrary finitely presented groups;
- Hilbert's Entscheidungsproblem for first-order logic.

## 9. Church-Turing thesis

The Church-Turing thesis is not a theorem but a foundational hypothesis: every function that can be computed by an effective procedure is computable by a Turing machine. It is supported by the equivalence of many independent models—lambda calculus, recursive functions, combinatory logic, register machines, and cellular automata—and by the failure to find an effective procedure outside these models.

The thesis is sometimes stated as a claim about human-computable functions. Because “effective” is informal, the thesis cannot be proved mathematically. It functions as a boundary condition for computability theory: results proved for Turing machines are interpreted as results about all effective computation.

## 10. Physical computation and the thesis

Real computers implement Turing machines approximately. They have finite memory, finite speed, and physical noise, but for any fixed finite computation they can simulate a Turing machine for arbitrarily many steps by adding memory. The Church-Turing thesis does not imply that every physical process is a Turing machine; quantum computers, for example, may compute functions outside classical probabilistic polynomial time if BQP is larger than BPP, though they still compute only computable functions in the unbounded sense.

## 11. Turing machines and complexity

Turing machines are the standard model for defining time and space complexity. A time bound \(T(n)\) limits the number of steps; a space bound \(S(n)\) limits the number of tape cells used. Complexity classes such as P, NP, PSPACE, and EXPTIME are defined by these bounds. The choice of machine model affects constants and polynomial factors but not the broad class memberships for reasonable bounds.

## 12. Limitations and philosophical issues

Turing machines model discrete, sequential, deterministic or nondeterministic computation on finite symbols. They do not directly model continuous computation, analog computation, quantum superposition, or probabilistic physical processes. Extensions such as oracle machines, interactive machines, and quantum Turing machines broaden the framework.

The halting problem shows that no algorithm can decide all instances of a natural computational question. This is not a practical inconvenience but a mathematical boundary: some sets are enumerable but not decidable, and some functions are not computable at all.

## 13. Detailed machine variants

### 13.1 Multi-tape machines

A multi-tape Turing machine has several tapes, each with its own head. It can simulate a one-tape machine by interleaving tape contents with separators on a single tape. The simulation may be slower but preserves computability.

Multi-tape machines are often used in complexity theory because they simplify algorithm descriptions. For example, sorting can be implemented more naturally on multiple tapes than on a single tape.

### 13.2 Nondeterministic machines

A nondeterministic Turing machine may have multiple possible transitions at a configuration. It accepts if at least one computation path accepts. Nondeterministic machines recognize recursively enumerable languages just like deterministic machines, but they can be exponentially faster for some problems.

Nondeterministic machines can be simulated deterministically by breadth-first search over configurations, but this may require exponential time and space. The simulation preserves computability but not efficiency.

### 13.3 Oracle machines

An oracle Turing machine has access to an external decision procedure for a set \(A\). It can query the oracle in one step and receive a yes/no answer. Oracle machines define relative computability and the arithmetical hierarchy.

The halting problem relative to an oracle may be decidable or undecidable depending on the oracle. For example, the halting problem for machines with access to the halting oracle is decidable, but the halting problem for machines with access to themselves is undecidable.

## 14. Detailed examples of computation

### 14.1 Deciding regular languages

A Turing machine can decide any regular language by simulating a DFA. It reads the input once, updates a state variable on its tape, and accepts if the final state is accepting. This takes linear time and constant space.

### 14.2 Deciding context-free languages

A Turing machine can decide any context-free language by simulating a pushdown automaton or by using a parsing algorithm such as CYK. The machine may use linear space for the stack or table, and polynomial time for parsing.

### 14.3 Undecidable problems

The halting problem is undecidable: no Turing machine can decide whether an arbitrary machine halts on an arbitrary input. This is proved by diagonalization. Other undecidable problems include universality, equivalence, and many semantic properties of programs.

## 15. Configuration and computation details

A configuration of a Turing machine records the current state, head position, and tape contents. Because the tape is infinite but only finitely many cells are nonblank, a configuration can be represented as a finite string. A computation is a sequence of configurations obtained by applying the transition function.

For decidability, a machine must halt on every input. For recognizability, it must halt only on accepting inputs; it may diverge on rejecting inputs. This distinction is crucial for recursively enumerable languages.

## 16. Encoding and universality

Turing machines require finite descriptions. A countable encoding maps each machine to a string over a fixed alphabet. This encoding makes it possible for a machine to inspect its own description or the description of another machine.

A universal Turing machine takes as input a description \(\langle M\rangle\) and an input string \(w\), and simulates \(M\) on \(w\). The description must encode the finite transition table in a finite alphabet. Universality is the mathematical basis of stored-program computers.

## 17. Church-Turing thesis details

The Church-Turing thesis is not a theorem but a foundational hypothesis: every effectively calculable function is computable by a Turing machine. It is supported by the equivalence of many independent models and by the failure to find an effective procedure outside these models.

The thesis is sometimes stated as a claim about human-computable functions. Because “effective” is informal, the thesis cannot be proved mathematically. It functions as a boundary condition for computability theory.

## 18. Physical computation

Real computers implement Turing machines approximately. They have finite memory, finite speed, and physical noise, but for any fixed finite computation they can simulate a Turing machine for arbitrarily many steps by adding memory. The Church-Turing thesis does not imply that every physical process is a Turing machine; quantum computers, for example, may compute functions outside classical probabilistic polynomial time.

## 19. Limitations

Turing machines model discrete, sequential, deterministic or nondeterministic computation on finite symbols. They do not directly model continuous computation, analog computation, quantum superposition, or probabilistic physical processes. Extensions such as oracle machines, interactive machines, and quantum Turing machines broaden the framework.

## 20. Detailed Turing machine examples

### 20.1 Deciding regular languages

A Turing machine can decide any regular language by simulating a DFA. It reads the input once, updates a state variable on its tape, and accepts if the final state is accepting. This takes linear time and constant space.

### 20.2 Deciding context-free languages

A Turing machine can decide any context-free language by simulating a pushdown automaton or by using a parsing algorithm such as CYK. The machine may use linear space for the stack or table, and polynomial time for parsing.

### 20.3 Undecidable problems

The halting problem is undecidable: no Turing machine can decide whether an arbitrary machine halts on an arbitrary input. This is proved by diagonalization. Other undecidable problems include universality, equivalence, and many semantic properties of programs.

## 21. Detailed configuration and computation

A configuration of a Turing machine records the current state, head position, and tape contents. Because the tape is infinite but only finitely many cells are nonblank, a configuration can be represented as a finite string. A computation is a sequence of configurations obtained by applying the transition function.

For decidability, a machine must halt on every input. For recognizability, it must halt only on accepting inputs; it may diverge on rejecting inputs. This distinction is crucial for recursively enumerable languages.

## 22. Detailed encoding and universality

Turing machines require finite descriptions. A countable encoding maps each machine to a string over a fixed alphabet. This encoding makes it possible for a machine to inspect its own description or the description of another machine.

A universal Turing machine takes as input a description \(\langle M\rangle\) and an input string \(w\), and simulates \(M\) on \(w\). The description must encode the finite transition table in a finite alphabet. Universality is the mathematical basis of stored-program computers.

## 13. Summary

Turing machines are finite controls with unbounded tape that formalize effective computation. They recognize decidable languages, enumerate recursively enumerable languages, and support universal simulation. The Church-Turing thesis identifies Turing-machine computability with effective computability. Turing machines are the foundation for computability theory, the halting problem, and the resource-bounded complexity classes studied in the next major area of computer science.

## Appendix A: Variants of the Turing machine

Many equivalent formulations of the Turing machine exist, all simulating each other with at most polynomial overhead:

- **Multi-tape TMs** have several tapes and heads; they recognize the same languages but can be exponentially faster than single-tape machines on some problems (e.g., copying or palindrome checking). Simulation of \(k\) tapes by one tape uses interleaving and costs polynomial slowdown.
- **Multi-head TMs** have several heads on one tape; similarly equivalent in power.
- **Off-line TMs** keep input on a separate read-only tape and use a work tape; this is the standard model for space complexity because work-tape cells measure space.
- **Nondeterministic TMs** allow multiple transitions per configuration; they recognize the same languages as deterministic TMs (by subset construction over configurations, though not efficiently) but define NP when time-bounded.
- **Counter machines** have a finite control and counters that can be incremented, decremented, and tested for zero. Two counters suffice for Turing-completeness; one counter gives a weaker model related to one-counter automata.
- **Linear bounded automata** restrict the tape to the input length; they recognize exactly the context-sensitive languages.

Each variant is useful for a different proof technique: multi-tape for efficient algorithms, off-line for space bounds, nondeterministic for NP, counters for simplicity, LBAs for the Chomsky hierarchy.

## Appendix B: Configurations and the halting problem

A configuration of a TM is a complete snapshot: state, head position, and tape contents. Since only finitely many cells are nonblank, a configuration is a finite object and can be encoded as a string. A computation is a (finite or infinite) sequence of configurations \(C_0\vdash C_1\vdash C_2\vdash\cdots\).

Decidability vs. recognizability:

- A language is **decidable** if some TM halts on every input, accepting members and rejecting nonmembers.
- A language is **recursively enumerable (RE)** if some TM halts and accepts exactly the members; on nonmembers it may reject or diverge.
- RE languages are closed under union, concatenation, and Kleene star but not complement; decidable languages are closed under complement.

The halting problem \(HALT=\{\langle M,w\rangle: M\text{ halts on }w\}\) is RE but not decidable. Proof by diagonalization: assume a decider \(H\) for HALT; construct \(D\) that on input \(\langle M\rangle\) simulates \(M\) on itself and does the opposite of \(H\)'s answer—if \(H\) says \(M\) halts on \(\langle M\rangle\), \(D\) diverges; if \(H\) says it doesn't, \(D\) halts. Running \(D\) on its own description yields a contradiction. This is the canonical undecidability argument and the template for Rice's theorem and many others.

## Appendix C: Space and time as resources

Unbounded Turing machines define computability; bounded TMs define complexity. The standard resource-bounded models:

- **Time:** a TM using \(O(t(n))\) steps on inputs of length \(n\). Deterministic polynomial time gives P; nondeterministic polynomial time gives NP.
- **Space:** a TM using \(O(s(n))\) tape cells. Deterministic logspace gives L; nondeterministic logspace gives NL; polynomial space gives PSPACE.
- **Alternation:** machines that can universally or existentially branch, giving the polynomial hierarchy and beyond.

The hierarchy theorems guarantee that more resources strictly increase power: \(\mathrm{DTIME}(t)\subsetneq\mathrm{DTIME}(t')\) for suitably larger \(t'\), and similarly for space. This is why complexity classes form a strict hierarchy even though we cannot always separate adjacent classes like P and NP.

## Appendix D: Exercises

1. Describe a two-tape TM that recognizes \(\{a^n b^n c^n\}\), then explain how to simulate it on a one-tape TM and what the slowdown is.
2. Prove that the language \(\{\langle M\rangle : M\text{ accepts some input}\}\) is RE but not decidable, by reducing HALT to it.
3. Show that every decidable language is RE, and give an example of an RE language that is not decidable.
4. Construct a counter machine with two counters that simulates a TM, explaining how tape cells are encoded in counters.
5. Explain why multi-tape TMs can be exponentially faster than single-tape TMs on some problems, and give an example.
6. Prove that RE languages are not closed under complement by exhibiting an RE language whose complement is not RE (the complement of HALT).
7. Research a nonstandard TM model (e.g., probabilistic TM, quantum TM, or oracle TM) and describe one way it differs from the standard model in power or resource usage.
