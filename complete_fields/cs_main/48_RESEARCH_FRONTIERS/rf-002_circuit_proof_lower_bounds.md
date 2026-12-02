---
id: rf-002
title: "Circuit and Proof Complexity Lower Bounds"
domain: research_frontiers
subdomain: lower_bounds
abstract: "Proving that explicit computational problems require large circuits or long proofs is a central frontier of complexity theory. This dossier covers circuit complexity (lower bounds for explicit functions), proof complexity (lower bounds for propositional proof systems), the natural proofs barrier, current best bounds, and open questions."
keywords: [circuit complexity, proof complexity, lower bounds, natural proofs, NP vs coNP, formula size, resolution]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Arora & Barak, 'Computational Complexity'", "Razborov & Rudich, 'Natural Proofs' (1997)", "Krajíček, 'Proof Complexity' (1995)", "Buss, 'Propositional Proof Complexity' surveys"]
evidence_class: mathematically_proven
related: [rf-001, rf-001]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/48_RESEARCH_FRONTIERS/rf-002_circuit_proof_lower_bounds.md
document_type: document
last_reviewed: 2026-11-25
---

# Circuit and Proof Complexity Lower Bounds


## Problem statement

Two related frontier problems:

1. **Circuit lower bounds**: Prove that an explicit function (e.g., SAT, matrix multiplication) requires Boolean circuits of super-polynomial size (or formula size super-polynomial).
2. **Proof complexity**: Prove super-polynomial lower bounds on the length of proofs in propositional proof systems (e and Resolution), which would imply NP ≠ coNP and hence P ≠ NP.

## History

- **1949–1960s**: Shannon's counting argument shows most functions need exponential circuits, but the function is non-explicit.
- **1961**: Paul, Shannon & Kinlan: parity requires depth-3 circuits of exponential size—first super-linear lower bound for an explicit function.
- **1980s**: Yao, Håstad: monotone circuit lower bounds for CLIQUE (exponential); Razborov's method.
- **1989**: Furst-Saxe-Sipser, Ajtai: AC0 lower bounds (parity not in AC0).
- **1993–94**: Razborov-Smolensky: AC0[p] lower bounds via polynomial approximations.
- **1997**: Razborov-Rudich "Natural Proofs" identifies a barrier.
- **2013–14**: Williams: new program connecting circuit lower bounds to algorithm design (ACC lower bounds for NEXP).
- **2019**: Hrubeš-Pudlák-Talebanfard: super-linear formula lower bounds for permanent via shift complexity.

## Formal formulation

- **Circuit size**: minimum number of gates in a Boolean circuit computing f.
- **Formula size**: minimum size of a formula (tree) computing f; formulas are weaker than circuits.
- **Depth**: minimum depth of a circuit of bounded fan-in computing f.
- **Proof system**: a polynomial-time checkable certificate system for tautologies; proof length lower bounds separate NP from coNP.

## Current knowledge

### Circuit lower bounds—best known

- **AC0**: parity requires exponential-size AC0 circuits (Ajtai, FSS, Håstad).
- **TC0**: MAJORITY not in AC0[p] for prime p (Razborov-Smolensky).
- **ACC**: NEXP ⊄ ACC (Williams 2011)—landmark result via algorithmic method.
- **Formula size**: super-linear lower bounds for explicit functions (Andreev's function: n^{3−o(1)}); cubic bounds for permanent in some models.
- **General circuits**: only linear bounds (3n−o(n) for explicit functions via gate elimination). Exponential lower bounds for general circuits remain open—the central problem.

### Proof complexity

- **Resolution**: exponential lower bounds known for pigeonhole principle (Haken 1985) and Tseitin tautologies on expanders (Urquhart, Ben-Sasson-Wigderson).
- **Cutting planes**: exponential lower bounds for clique-coloring tautologies (Pudlák).
- **General proof systems**: super-polynomial lower bounds would imply NP ≠ coNP; no super-polynomial lower bounds known for any reasonable system capable of p-simulation of all others (e.g., Extended Frege).

## Approaches

1. **Random restrictions / switching lemma**: core technique for AC0-type bounds; limited by natural proofs.
2. **Polynomial method / approximation**: Razborov-Smolensky; extended to ACC.
3. **Algorithmic method** (Williams): design faster algorithms for circuit problems → derive lower bounds. Broke the ACC barrier.
4. **Geometric complexity theory**: representation-theoretic approach; no conclusive results.
5. **Meta-complexity**: connections to MCSP, minimum circuit size problem.
6. **Proof complexity**: feasible interpolation, feasible disjunction, interpolation theorems.

## Evidence and intuition

- Decades of effort have produced bounds only for restricted circuit classes; general circuits resist all techniques.
- The counting argument guarantees hard functions exist but they're non-explicit.
- Cryptographic assumptions (PRGs) imply explicit functions are hard for non-uniform circuits—so proving lower bounds unconditionally would separate complexity from cryptography.

## Limitations and open questions

- Can we prove super-linear lower bounds for general circuits? Even quadratic bounds are open.
- Is NP ≠ coNP? Equivalent to super-polynomial proof complexity lower bounds.
- Can the algorithmic method reach NC1, NC, or general circuits?
- Does MCSP have polynomial-time algorithms? Meta-complexity questions are intertwined.

## Confidence level

**High confidence problems are open.** Exponential lower bounds for general circuits are considered among the hardest open problems in mathematics; no resolution claimed. Incremental progress (new techniques for restricted classes) is the realistic near-term outcome.

## Formal definitions in detail

### Circuit models

A **Boolean circuit** is a directed acyclic graph whose internal nodes are gates from a basis $B$ (e.g., $\{\mathrm{AND}, \mathrm{OR}, \mathrm{NOT}\}$ or $\{\mathrm{NAND}\}$) and whose sources are input variables $x_1, \dots, x_n$. The **size** $|C|$ is the number of gates; the **depth** is the longest path from an input to the output. A **formula** is a circuit whose underlying graph is a tree — every gate has fan-out 1. Formulas cannot share subcomputations, so formula size is always at least circuit size for the same function and can be exponentially larger.

Standard circuit classes form a hierarchy by depth and gate type:

| Class | Depth | Gates | Key property |
|---|---|---|---|
| AC0 | $O(1)$ | unbounded fan-in AND/OR/NOT | cannot compute parity |
| AC0[p] | $O(1)$ | + MOD_p | cannot compute MAJORITY (prime p) |
| ACC | $O(1)$ | + MOD_m (composite) | NEXP ⊄ ACC (Williams) |
| TC0 | $O(1)$ | + threshold/MAJORITY | contains MAJORITY at depth 2 |
| NC^i | $O(\log^i n)$ | fan-in 2 | poly-size, polylog depth |
| NC | $\bigcup_i$ NC^i | fan-in 2 | believed strictly inside P |
| P/poly | poly size, unbounded depth | any | non-uniform polynomial size |

A **monotone circuit** uses only AND/OR gates (no negation) and computes a monotone function. Monotone lower bounds are technically easier because negation is forbidden, yet they already produced the first exponential bounds for an explicit function (Razborov's CLIQUE bound).

### Proof systems

A **propositional proof system** is a polynomial-time function $f$ such that the range of $f$ is exactly the set of propositional tautologies. Equivalently, proofs are strings $\pi$ such that a poly-time verifier $V(\phi, \pi)$ accepts iff $\phi$ is a tautology. The **proof complexity** of $\phi$ in system $S$ is the minimum length of a proof of $\phi$ in $S$. A super-polynomial lower bound for a system $S$ that p-simulates all others implies NP ≠ coNP.

Key systems in order of strength (roughly): Resolution < Cutting Planes < Polynomial Calculus < Nullstellensatz < Extended Frege < Frege. Extended Frege allows extension variables (definitions), making it strong enough to plausibly capture all of mathematics — which is why lower bounds for it are so hard.

## Theorem–proof pairs

### Theorem (Furst–Saxe–Sipser / Ajtai / Håstad, 1981–86). Parity is not in AC0; in fact it requires AC0 circuits of size $2^{\Omega(n^{1/(d-1)})}$ at depth $d$.

*Proof sketch via the switching lemma.* A **random restriction** fixes each input variable independently to 0, 1, or leaves it free with probabilities chosen so that about $n^{1/(d-1)}$ variables remain. The switching lemma states that with high probability, a size-$s$ depth-2 AND/OR circuit, under a random restriction, simplifies to a function depending on few variables (a decision tree of small depth). Iterating layer by layer, a depth-$d$ AC0 circuit computing parity collapses to a function that cannot depend on enough variables to compute parity — contradiction. The quantitative version gives exponential size lower bounds for constant depth.

### Theorem (Razborov, 1985). Any monotone circuit computing CLIQUE on $n$-vertex graphs requires size $n^{\Omega(\log n)}$; stronger bounds give $2^{\Omega(\sqrt{n})}$-type results for the clique vs. independent set tautology.

*Proof idea.* Razborov assigns to each monotone circuit a "clique function" approximation: any monotone circuit can be approximated by a small set of monomials (terms) that are either mostly-cliques or mostly-independent sets. A counting/approximation argument shows a small monotone circuit cannot distinguish cliques from independent sets well enough to compute the exact function. This was the first super-polynomial lower bound for an explicit function — and it was *monotone*, sidestepping the need to handle negation.

### Theorem (Razborov–Smolensky, 1987–93). MAJORITY is not in AC0[p] for prime p.

*Proof idea.* Over $\mathrm{GF}(p)$, MOD_p gates compute low-degree polynomials. If MAJORITY had a constant-depth AC0[p] circuit, it would be approximated by a low-degree polynomial over $\mathrm{GF}(p)$. But MAJORITY has high approximate degree over every field — a result following from discrepancy/Paturi-style lower bounds on the approximate degree of symmetric functions. Contradiction.

### Theorem (Williams, 2011). NEXP ⊄ ACC.

*Proof idea — the algorithmic method.* Suppose NEXP ⊆ ACC. Then satisfiability of ACC circuits with $n$ inputs can be solved in $2^{n}/n^{\omega(1)}$ time (a barely-better-than-trivial algorithm). Williams shows such an algorithm implies a nondeterministic ACC satisfiability algorithm running in $2^{n(1-\varepsilon)}$ time, which via the nondeterministic time hierarchy theorem contradicts NEXP ⊆ ACC. The key insight: *designing algorithms for circuit problems yields lower bounds* — a reversal of the usual direction.

### Theorem (Haken, 1985). Resolution requires exponential-size proofs of the pigeonhole principle PHP_n.

*Proof idea.* PHP_n states that $n+1$ pigeons cannot be placed in $n$ holes with at most one pigeon per hole. In Resolution, each clause is a disjunction of literals; a resolution step combines $C \lor x$ and $D \lor \neg x$ into $C \lor D$. Haken showed any resolution refutation of PHP_n must contain clauses of width $\Omega(n)$, and there are exponentially many such wide clauses — hence exponential proof length. Ben-Sasson and Wigderson extended this to Tseitin tautologies on expander graphs.

## Worked example: gate elimination and the 3n − o(n) bound

The best known lower bound for *general* circuits computing an explicit function is about $3n - o(n)$ gates, proved by gate elimination. Consider the Andreev function or an explicit function $f$ on $n$ variables. The technique: take a minimal circuit for $f$, restrict most inputs to constants, and argue that each remaining gate must compute a distinct subfunction — if two gates compute the same function on the restricted inputs, one can be merged, contradicting minimality. Counting distinct subfunctions on $k$ remaining inputs gives a lower bound on the number of gates. This yields linear bounds but is stuck far below the exponential counting bound because the argument is too weak to handle sharing.

## Why lower bounds are so hard — structural reasons

1. **Counting vs. explicitness.** Shannon's counting argument proves *most* functions need exponential circuits, but a random function has no short description. Proving lower bounds for *explicit* functions requires exploiting structure that the counting argument cannot see.

2. **Non-uniformity.** Circuits are non-uniform: they may differ for each input length. This makes diagonalization (which works for uniform classes like P vs NP) fail; a circuit for length $n$ can "know" $n$.

3. **Negation.** Monotone lower bounds are achievable because monotone circuits cannot cancel terms. General circuits can use NOT gates to compute cancellations that evade approximation arguments — this is why Razborov's monotone bound does not extend to general circuits.

4. **Sharing.** Formulas are trees; circuits are DAGs. Sharing subcomputations makes circuits exponentially more powerful than formulas for some functions, and all current lower bound techniques struggle with the sharing.

## Counterexamples and boundary cases

- **PARITY vs. AC0.** Parity is the canonical hard function for constant-depth circuits, yet it is trivially in NC1 (a chain of XORs). This shows depth, not size, is the binding constraint for AC0.
- **MAJORITY.** MAJORITY is in TC0 (depth 2: threshold gates) but not in AC0[p] for prime p — a separation that holds only because threshold gates are added. With MAJORITY gates, even PARITY becomes easy (MAJORITY of ±1 inputs computes sign of sum, which relates to counting).
- **Permanent vs. determinant.** The permanent is #P-hard to compute exactly; the determinant is in NC2 (via matrix powering / Csanky). Valiant's theorem that the permanent is complete for #P is a *counting* analog of NP-completeness, not a circuit lower bound — no super-polynomial lower bound for permanent over general circuits is known, though Hrubeš–Pudlák–Talebanfard proved strong *formula* lower bounds.
- **Natural proofs barrier in action.** Razborov–Rudich showed that any proof showing a large, constructive property implies circuit lower bounds would break PRGs. Since we believe PRGs exist, such proofs cannot exist — explaining why 30 years of effort produced only restricted-class bounds.

## Comparison: size vs. depth vs. formula lower bounds

| Target | Best known | Barrier |
|---|---|---|
| AC0 size for parity | $2^{\Omega(n^{1/(d-1)})}$ depth $d$ | tight up to constants |
| AC0[p] size for MAJORITY | exponential | natural proofs don't apply (p fixed) |
| ACC for NEXP | $\mathrm{NEXP} \not\subseteq \mathrm{ACC}$ | algorithmic method reached here |
| TC0 size for explicit f | weak (no exponential bounds) | open |
| General circuit size for explicit f | $3n - o(n)$ | exponential bounds open |
| Formula size for explicit f | $n^{3-o(1)}$ (Andreev), $n^{3}$ permanent (HPT) | quadratic+ open |
| Resolution proof length | exponential for PHP, Tseitin | Extended Frege open |
| Extended Frege proof length | none super-polynomial | NP ≠ coNP open |

## Exercises

1. Prove that formula size can be exponentially larger than circuit size by exhibiting a function family (hint: consider functions computed by circuits with massive sharing, e.g., the "iterated" functions or storage-access functions).
2. Sketch the switching lemma for depth-2 circuits: show that under a random restriction with survival probability $p$, a size-$s$ AND/OR circuit simplifies to a decision tree of depth $O(p^2 s)$ with high probability.
3. Explain why Razborov's monotone CLIQUE lower bound does not imply a lower bound for general circuits computing CLIQUE (hint: negation allows computing the clique function via independent set and complement).
4. Show that if NP ⊆ P/poly then PH collapses to $\Sigma_2^p$ (Karp–Lipton theorem).

## The algorithmic method in detail

Williams' program reverses the traditional flow. Instead of proving lower bounds directly, one designs a *fast algorithm* for a circuit problem (e.g., satisfiability of ACC circuits), then uses the algorithm's existence to derive a contradiction with a hierarchy theorem, yielding a lower bound. The 2011 result NEXP ⊄ ACC works as follows:

1. **Algorithm:** Give an algorithm for ACC-SAT on $n$ inputs running in $2^n / n^{\omega(1)}$ time — barely faster than exhaustive search.
2. **Nondeterministic version:** Convert this into a *nondeterministic* algorithm for ACC-SAT running in $2^{n(1-\varepsilon)}$ time, using the algorithm's structure to guess and verify.
3. **Contradiction:** If NEXP ⊆ ACC, then every NEXP language reduces to ACC-SAT, giving a nondeterministic $2^{n(1-\varepsilon)}$ algorithm for an NEXP-complete problem. But the nondeterministic time hierarchy theorem says NTIME($2^{n}$) ⊋ NTIME($2^{n(1-\varepsilon)}$), contradiction.

The method has since been extended: Williams and others proved lower bounds for ACC with threshold gates, for formulas, and for NQP (nondeterministic quasi-polynomial time) against ACC — approaching the frontier of general circuits. The key open question: can the algorithmic method be pushed to reach NC1, NC, or P/poly?

## Meta-complexity: the circuit size problem as a bridge

The **Minimum Circuit Size Problem (MCSP)** asks: given the truth table of a Boolean function $f$ and a parameter $s$, is $f$ computable by a circuit of size $s$? MCSP is in NP (the small circuit is a certificate) but not known to be NP-complete. Its status is deeply connected to circuit lower bounds:

- If MCSP is NP-complete, then PH collapses to $\mathrm{ZPP}^{\mathrm{NP}}$ — a strong collapse suggesting P ≠ NP via a different route.
- If MCSP is in P (or even in BPP), then one can use it to *find* small circuits, potentially proving lower bounds via search-to-decision.
- Cryptographic pseudorandom generators imply MCSP is hard on average — so proving MCSP easy would break crypto, while proving it hard connects to natural proofs.

MCSP thus sits at the nexus of circuit complexity, cryptography, and proof complexity — a rare problem whose resolution would illuminate multiple frontiers simultaneously.

## Proof complexity: deeper structure

Propositional proof systems can be classified by their ability to reason about counting, symmetry, and algebra. The **feasible interpolation** technique connects proof lower bounds to circuit lower bounds: if a proof system has feasible interpolation, then a super-polynomial proof lower bound for it implies a super-polynomial circuit lower bound for an explicit function. This is why lower bounds for strong systems (Extended Frege) are so valuable — they would imply circuit lower bounds.

The **Pigeonhole Principle** is the canonical hard tautology for weak systems. Its resolution lower bound is exponential, but stronger systems (cutting planes, polynomial calculus) handle it efficiently — showing that proof strength matters enormously. The challenge is finding tautologies hard for *all* strong systems; candidates include Tseitin formulas on expanders, random k-CNF tautologies, and the clique-coloring tautologies.

## Exercises (continued)

5. Show that if formula size for a function is $2^{\Omega(n)}$, then circuit size is also $2^{\Omega(n)}$ (hint: a circuit of size $s$ can be unfolded into a formula of size at most $4^s$ or similar — relate the bounds).
6. Explain why the switching lemma fails for AC0[p] circuits with MOD_p gates (hint: MOD_p gates compute parity-like functions that are not simplified by random restrictions).
7. Prove that if MCSP ∈ P then there is a polynomial-time algorithm that, given a truth table, outputs a circuit of size at most $s$ if one exists (use self-reducibility).
8. Sketch why a super-polynomial lower bound for Extended Frege would imply NP ≠ coNP (hint: a p-bounded proof system for all tautologies would put coNP ⊆ NP, hence NP = coNP).

## Further reading (continued)

- Williams, "Algorithms for circuits and circuits for algorithms" (2014) — the programmatic survey.
- Oliveira & Santhanam, "P, NP, and the hardness of being helped" (2017) — connections between circuit lower bounds and derandomization.
- Krajíček's *Proof Complexity* — chapters on feasible interpolation and lower bound techniques.
- Oliveira, "Algorithms versus circuit lower bounds" (2018) — survey of the algorithmic method.

## Synthesis

Circuit and proof complexity lower bounds represent the two most direct attacks on P vs NP: prove that explicit functions require large circuits, or that tautologies require long proofs. Both have produced spectacular results for restricted models (AC0, ACC, monotone circuits, Resolution) but remain stuck at linear bounds for general circuits and polynomial bounds for strong proof systems. The algorithmic method offered a genuinely new direction, and meta-complexity problems like MCSP may provide the bridge between these frontiers and practical cryptography. Progress here is incremental but real — each new technique expands the frontier of what can be proven.
