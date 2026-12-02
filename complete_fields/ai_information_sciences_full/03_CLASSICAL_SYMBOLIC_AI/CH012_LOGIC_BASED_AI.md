---
domain_id: AIIS-03-012
title: Logic-Based AI — Propositional and First-Order Logic, Resolution, and Reasoning Systems
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div01-03
keywords: [propositional logic, first-order logic, resolution, unification, theorem proving, logic programming, answer set programming, description logics, non-monotonic reasoning]
evidence_labels: [ESTABLISHED, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/03_CLASSICAL_SYMBOLIC_AI/CH012_LOGIC_BASED_AI.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Logic-Based AI

## Abstract

Logic-based AI implements intelligent reasoning through formal deduction: given premises, derive conclusions that necessarily follow. This chapter covers the logical foundations — propositional and first-order predicate logic, their semantics and proof theory — and the inference machinery: truth tables, resolution and unification, backward and forward chaining, logic programming (Prolog), answer set programming, description logics for ontologies, and non-monotonic reasoning for incomplete knowledge. We analyze the trade-offs between expressiveness and tractability that define the logic-AI landscape, and assess where symbolic reasoning remains competitive against statistical methods — theorem proving, formal verification, knowledge representation, and the neuro-symbolic integration emerging in Chapter 15.

## Keywords

propositional logic, first-order logic, resolution, unification, theorem proving, logic programming, Prolog, answer set programming, description logics, non-monotonic reasoning

## 1. Propositional Logic: The Foundation

[ESTABLISHED] **Syntax**: formulas built from atomic propositions (p, q, …) via connectives ¬, ∧, ∨, →, ↔. **Semantics**: truth assignments to atoms; a formula is satisfied if it evaluates to true. **Validity**: true under all assignments (tautology); **satisfiability (SAT)**: true under some assignment — NP-complete (Chapter 10).

**Inference rules**: modus ponens (from P→Q and P infer Q), resolution (from (A∨B) and (¬A∨C) infer B∨C), and others. A **proof system** derives theorems; soundness (only valid conclusions) and completeness (all valid conclusions derivable) are the gold standard — both hold for propositional logic.

**Normal forms**: CNF (∧ of ∨-clauses) enables resolution; DNF for canonical representation. Conversion to CNF can cause exponential blowup — the first tractability wall.

## 2. First-Order Predicate Logic (FOL)

[ESTABLISHED] FOL adds **terms** (constants, variables, function symbols), **predicates** (relations over terms), and **quantifiers** ∀, ∃. Example: ∀x (Bird(x) → CanFly(x)) ∧ Penguin(tweety) → ¬CanFly(tweety) — wait, this requires additional axioms; the example illustrates the syntax.

**Semantics**: interpretations assign domains to variables and meanings to predicates; a formula is true under an interpretation if satisfied. **Validity** is truth under all interpretations.

**Expressive power**: FOL can express arithmetic, sets, most of mathematics — its expressive completeness is both strength and curse.

**Undecidability**: FOL validity is **semidecidable** — a complete proof procedure will find a proof if the formula is valid, but may run forever on invalid formulas. This is the fundamental limit on automated reasoning in FOL.

## 3. Resolution and Unification: The Engine of FOL Reasoning

[ESTABLISHED] **Resolution** is the inference rule underlying most FOL theorem provers. To use it, formulas are converted to **clausal form** (disjunctions of literals) and **Skolemized** (existential quantifiers eliminated via function symbols — preserves satisfiability, not validity).

**Unification**: the algorithm determining whether two terms can be made identical by substitution — the computational heart of resolution. For literals P(t_1,…,t_n) and P(s_1,…,s_n), find most general unifier (MGU) σ such that σ(t_i) = σ(s_i). Unification is decidable and efficient (nearly linear).

**Resolution rule**: from clauses (L ∨ C_1) and (¬L' ∨ C_2) where L and L' unify with MGU σ, infer σ(C_1 ∨ C_2). Resolution is **refutation-complete**: a set of clauses is unsatisfiable iff resolution derives the empty clause.

**Proof by contradiction**: to prove theorem T from axioms A, show A ∧ ¬T is unsatisfiable — negate the goal, convert to clauses, resolve to contradiction.

## 4. Logic Programming: Prolog and Beyond

[ESTABLISHED] **Prolog** (Colmerauer & Roussel, 1972) implements logic programming: programs are sets of Horn clauses (at most one positive literal per clause), execution is SLD resolution with backward chaining.

**Example**:

```
parent(tom, bob).
parent(bob, ann).
ancestor(X, Y) :- parent(X, Y).
ancestor(X, Z) :- parent(X, Y), ancestor(Y, Z).
```

Query `ancestor(tom, ann)` triggers backward chaining: try parent(tom,Y), unify, recurse.

**Semantics**: least Herbrand model — the minimal set of ground facts entailed by the program. Prolog's execution is sound and complete for definite clauses but has **negation-as-failure** issues (incomplete for general logic programs).

**Answer Set Programming (ASP)**: extends logic programming with stable model semantics — handles disjunction, negation, and defaults; used for planning, configuration, and knowledge representation where Prolog's limitations bind.

## 5. Description Logics and Ontologies

[ESTABLISHED] **Description Logics (DLs)** are decidable fragments of FOL designed for ontologies — the logic underlying OWL (Web Ontology Language) and knowledge graphs.

**Core constructs**: concepts (classes), roles (properties), individuals; constructors like intersection (⊓), union (⊔), negation (¬), existential (∃R.C), universal (∀R.C) restrictions.

**Trade-off spectrum**: more expressive DLs (SHOIN, the basis of OWL-DL) are ExpTime-complete; less expressive (EL++, used in SNOMED CT medical ontology) are PTIME — the expressivity/tractability frontier.

**Reasoning services**: subsumption (is concept A more specific than B?), classification (compute concept hierarchy), instance checking (does individual satisfy concept?), realization (assign individuals to concepts). These power ontology-based data access and semantic web reasoning.

## 6. Non-Monotonic Reasoning [CONTESTED as unified framework]

[ESTABLISHED problem] Classical logic is **monotonic**: adding premises never retracts conclusions. But human/AI reasoning is non-monotonic — new information can overturn old conclusions. "Birds fly; penguins are birds; penguins don't fly" — the third fact overrides the first for penguins.

**Approaches**:

- **Default logic** (Reiter, 1980): rules with defaults and justifications; extensions are maximal consistent sets.
- **Circumscription** (McCarthy, 1980): minimize abnormal predicates — "things are normal unless proven otherwise."
- **Autoepistemic logic**: reasoning about one's own beliefs.
- **Answer Set Programming**: stable models as non-monotonic semantics.
- **Probabilistic/Bayesian approaches**: replace logical certainty with degrees of belief — the statistical alternative.

[CONTESTED] No single non-monotonic formalism has won consensus; different systems suit different domains. The statistical turn (Bayesian networks, Chapter 8) offers an alternative that handles uncertainty probabilistically rather than logically.

## 7. Logic-Based AI Systems: From Theorem Proving to Planning

[ESTABLISHED] Major applications:

- **Automated theorem proving**: resolution-based provers (Vampire, E, SPASS) compete in CASC; verified mathematical proofs (Coq, Isabelle, Lean) combine interactive and automated proving — the latter underpin modern formal verification of software and hardware.
- **Logic-based planning**: Situation calculus, event calculus — reasoning about actions and change (Chapter 14 develops planning).
- **Knowledge representation**: description logics for ontologies, semantic web, enterprise knowledge graphs.
- **Expert systems**: production systems using logical rules (Chapter 13).
- **Program verification**: Hoare logic, separation logic — proving program correctness.

## 8. Strengths, Limitations, and the Neuro-Symbolic Turn

**Strengths** [ESTABLISHED]:

- **Interpretability**: proofs and derivations are human-readable — unlike neural networks' opaque weights.
- **Compositionality**: systematic generalization — rules apply wherever their conditions match.
- **Correctness guarantees**: sound inference never produces false conclusions.
- **Data efficiency**: logical rules generalize from few examples.

**Limitations** [ESTABLISHED]:

- **Knowledge acquisition bottleneck**: encoding domain knowledge as formal axioms is slow, expensive, and error-prone — the expert-systems lesson (Chapter 13).
- **Brittleness**: systems fail outside their axiomatized domains; commonsense knowledge is vast and hard to formalize (frame problem, Chapter 5).
- **Expressiveness vs. tractability**: FOL is undecidable; restricted logics are decidable but limited.
- **Uncertainty handling**: classical logic is binary; real-world reasoning needs probabilities — motivating probabilistic logics and Markov logic networks.

**Neuro-symbolic integration** [EMERGING]: combining neural perception with symbolic reasoning — neural theorem provers, differentiable logic, LLMs augmented with theorem provers. Chapter 15 develops this frontier in detail.

## 9. Proof Theory: Natural Deduction and Sequent Calculus [ESTABLISHED]

Beyond resolution, two proof systems structure logical reasoning:

- **Natural deduction** (Gentzen, 1935): introduction and elimination rules for each connective — mirrors human reasoning patterns; basis of Coq, Agda, Lean interactive theorem provers.
- **Sequent calculus**: systematic proof search via sequents (Γ ⊢ Δ) — basis of many automated provers; cut-elimination theorem enables proof normalization.

**Interactive theorem proving**: humans guide proof search in systems like Coq, Isabelle, Lean — combining human insight with machine verification. Used for: formal verification of software (seL4, CompCert), mathematics formalization (Flypitch project verifying sphere eversion), and verified ML components.

## 10. Automated Theorem Proving: Systems and Achievements [ESTABLISHED]

**Resolution-based provers**: Vampire, E, SPASS — compete in CASC (CADE ATP System Competition); handle first-order logic with paramodulation (equality reasoning).

**Superposition**: extension of resolution for equational theories — the dominant approach for first-order theorem proving with equality.

**SMT-based proving**: use SMT solvers for quantified formulas — combining SAT efficiency with theory reasoning.

**Learning-assisted proving**: neural guidance for proof search (ENIGMA, Thor) — the neuro-symbolic approach to ATP.

**Achievements**: verification of hardware (Intel, AMD use formal methods), software verification (seL4 microkernel), mathematical proofs (Four Color Theorem, Kepler conjecture via HOL Light and Isabelle), and increasingly AI system verification (Chapter 15).

## 11. Description Logic Reasoning Algorithms [ESTABLISHED]

**Tableau algorithms**: systematically explore concept satisfiability via decomposition rules — the standard DL reasoning method; exponential worst-case but optimized heavily.

**Completion algorithms**: for tractable DLs (EL, EL++), use saturation-based reasoning — polynomial time; basis of SNOMED CT's 350,000+ concepts.

**Optimizations**: absorption (precompute common patterns), told cycles, incremental reasoning — make industrial ontologies tractable.

**Query answering**: conjunctive query answering over DL knowledge bases — combines DL reasoning with database techniques; basis of ontology-based data access.

## 12. Logic Meets Probability: Probabilistic Logics [EMERGING]

Classical logic is binary; real reasoning involves uncertainty. Bridges:

- **Markov logic networks** (Richardson & Domingos, 2006): weighted first-order formulas — probability of a world proportional to product of formula weights; combines logic's expressivity with probability's uncertainty.
- **ProbLog / distributional semantics**: probabilistic logic programming — Prolog with probabilistic facts.
- **Fuzzy logic** (Zadeh): graded truth values μ ∈ [0,1] — approximate reasoning under vagueness.
- **Bayesian logic programs**: probabilistic rules with Bayesian semantics.

[EMERGING] These hybrids are less dominant than pure neural approaches but provide principled uncertainty handling for symbolic reasoning — relevant to neuro-symbolic systems.

## 13. Logic in Program Verification and Hardware Design [ESTABLISHED]

[ESTABLISHED] Logic-based AI techniques underpin formal verification — proving systems correct:

- **Hoare logic**: {P} S {Q} triples — partial correctness of programs; basis of verification tools.
- **Model checking**: exhaustively verify finite-state systems against temporal logic specifications — used for hardware protocols, concurrent systems.
- **Theorem proving for software**: seL4 microkernel verified in Isabelle; CompCert verified C compiler; AWS uses automated reasoning for cryptographic proofs.
- **Hardware verification**: Intel, AMD, IBM verify processor designs with theorem provers — billions of transistors where simulation is insufficient.

This is logic-AI's most commercially successful niche: where correctness matters more than flexibility, formal methods provide guarantees no statistical method can match.

## 14. Modal and Temporal Logics in AI [ESTABLISHED]

**Modal logics** extend classical logic with operators for necessity (□) and possibility (◇):

- **Epistemic logic**: □_i φ means "agent i knows φ" — multi-agent knowledge representation; used in distributed systems, game theory.
- **Deontic logic**: obligations and permissions — normative reasoning for AI ethics and legal AI.
- **Temporal logic**: LTL (linear time — properties of infinite execution traces), CTL (branching time — computation trees); used in formal verification of hardware, software, and protocols.

**Applications**: model checking (verify systems against temporal specifications), planning with temporal constraints, multi-agent epistemic reasoning — the logical foundation for verified autonomous systems.

## 15. Logic Programming Paradigms Beyond Prolog [ESTABLISHED]

- **Answer Set Programming (ASP)**: stable model semantics — handles disjunction, negation, defaults; used in planning, configuration, knowledge representation.
- **Datalog**: function-free Horn clauses — the database query language; foundation of knowledge graph querying (SPARQL is Datalog-like).
- **Functional logic programming**: Curry, Mercury — combines logic and functional paradigms.
- **Concurrent logic programming**: Guarded Horn Clauses — parallel execution for concurrent systems.

[ESTABLISHED] These variants address Prolog's limitations: negation-as-failure issues, lack of disjunction, single-threaded execution — expanding logic programming's applicability.

## 16. Logic and Knowledge Representation Synergy [ESTABLISHED]

Logic is one of several KR formalisms; it interacts with others:

- **Frames + logic**: frame systems (Minsky) with logical axioms — hybrid representation.
- **Semantic networks + logic**: networks as graphical notation for logical formulas — knowledge graphs with logical semantics.
- **Ontologies + DL**: description logics provide formal semantics for ontologies — OWL is a DL.
- **Rules + logic**: production rules as forward-chaining theorem proving — expert systems as applied logic.

[ESTABLISHED] Modern knowledge representation increasingly integrates logical and statistical methods — probabilistic logics, neural-symbolic systems (Chapter 15), and LLM-augmented reasoning.

## 17. Logic-Based Planning and Reasoning About Action [ESTABLISHED]

The **situation calculus** (McCarthy & Hayes, 1969): reify situations as first-order terms; actions as functions transforming situations; frame axioms specify what doesn't change. Elegant but requires complete specification — impractical for real domains.

The **event calculus** (Kowalski & Sergot, 1986): events initiate/terminate fluents — better for narrative reasoning and planning.

**Practical planning logics**: STRIPS (Chapter 14) simplifies situation calculus for tractable planning; PDDL provides the standard specification language.

[ESTABLISHED] Logic-based planning influenced classical planning but was largely supplanted by more efficient specialized algorithms — the symbolic planning tradition persists in formal methods and verification.

## 18. Logic in Neural Network Verification [EMERGING]

[EMERGING] Using logic to verify neural networks:

- **SMT-based verification**: encode network as constraints; prove properties (robustness, output bounds) via SMT solvers — works for small networks, scales poorly.
- **Abstract interpretation**: over-approximate network behavior — faster but less precise.
- **Interval arithmetic / bound propagation**: propagate input bounds through network — cheap robustness checks.
- **Neural network verification competition** (VNN-COMP): annual benchmark for verification tools.

[EMERGING] As AI systems deploy in safety-critical domains, formal verification of neural networks is an active research area — connecting logic-based AI to modern deep learning (Chapter 15).

## 19. Logic Programming in Practice [ESTABLISHED]

Prolog and related languages in real applications:

- **Expert systems**: early MYCIN-style systems used logic programming — the rule-based paradigm (Chapter 13).
- **Knowledge representation**: ontologies, semantic web — description logics power OWL reasoning.
- **Program analysis**: abstract interpretation, model checking — logic-based verification.
- **Databases**: Datalog as query language — foundation of deductive databases.
- **AI planning**: situation calculus, event calculus — logical planning formalisms.

[ESTABLISHED] Logic programming persists in niches requiring formal guarantees — but has been largely displaced by more flexible paradigms in general AI.

## 20. The Limits of Logical AI [CONTESTED/ESTABLISHED]

[ESTABLISHED] Fundamental limitations:

- **Undecidability**: FOL validity is semidecidable — no algorithm decides all logical truths.
- **Knowledge acquisition**: encoding domain knowledge as axioms is slow and expensive — the expert-systems lesson.
- **Brittleness**: systems fail outside axiomatized domains — commonsense is vast and hard to formalize.
- **Uncertainty**: classical logic is binary; real reasoning needs probabilities — motivating probabilistic extensions.

[CONTESTED] Whether these are fundamental limits or engineering challenges remains debated — neuro-symbolic systems (Chapter 15) attempt to overcome them via learning.

## 21. Logic in AI Ethics and Governance [ESTABLISHED/EMERGING]

[ESTABLISHED] Logical methods in AI governance:

- **Deontic logic**: obligations and permissions — formalizing ethical constraints on AI behavior.
- **Epistemic logic**: knowledge and belief — multi-agent reasoning about what AI systems know.
- **Temporal logic**: specifying temporal properties — "always eventually safe" for autonomous systems.
- **Policy specification**: formal rules governing AI behavior — compliance checking, audit trails.

[EMERGING] As AI systems become more autonomous, formal specification of their permitted behavior becomes critical — logic provides the language for this (ethics/governance divisions).

## 22. Logic and the Neurosymbolic Synthesis [EMERGING]

[EMERGING] How logic integrates with neural systems:

- **Differentiable logic**: fuzzy/differentiable approximations of logical operators — trainable "logic layers."
- **Neural theorem proving**: LLMs or transformers proving theorems — neural generation + symbolic verification.
- **Logic-augmented networks**: neural nets with logical constraints — guaranteed properties.
- **LLM + solver**: LLM generates logical forms; solver verifies — "generate-and-test" architecture.

[EMERGING] This is the practical frontier — combining neural flexibility with symbolic guarantees (Chapter 15 develops this in detail).

## 23. Logic in Knowledge Graphs and Semantic Web [ESTABLISHED]

[ESTABLISHED] Description logics power the semantic web:

- **OWL (Web Ontology Language)**: based on description logics — formal semantics for ontologies.
- **RDF/RDFS**: resource description framework — graph-based knowledge representation.
- **SPARQL**: query language for RDF — Datalog-like semantics.
- **Reasoning services**: subsumption, classification, instance checking — DL reasoners (Pellet, HermiT, Fact++).

[ESTABLISHED] Knowledge graphs combine symbolic structure (ontologies, relations) with data — powering semantic search, question answering, and enterprise knowledge management.

## 24. Logic and Program Synthesis [EMERGING]

[EMERGING] Logic-based program synthesis:

- **Inductive logic programming (ILP)**: learn logic programs from examples — FOIL, Progol.
- **Program synthesis from specifications**: generate programs satisfying logical specs — Sketch, Rosette.
- **Neural-guided synthesis**: LLMs generating code + symbolic verification — AlphaCode, Codex + tests.
- **Verified synthesis**: synthesis with formal guarantees — certified programs.

[EMERGING] This connects logic-based AI to modern AI code generation — the neuro-symbolic frontier for software engineering.

## 25. Conclusion / Synthesis

Logic-based AI implements intelligence as formal deduction — the oldest AI paradigm and the one with the strongest correctness guarantees. The progression from propositional logic (tractable but weak) to FOL (expressive but undecidable) to restricted logics (description logics, logic programs) maps the expressivity/tractability frontier that defines symbolic AI. Resolution and unification provide efficient inference; logic programming provides executable knowledge; non-monotonic extensions handle real-world incompleteness. The paradigm's limits — knowledge acquisition, brittleness, binary certainty — motivated the statistical turn, but its strengths — interpretability, compositionality, guarantees — ensure its persistence in verification, knowledge representation, and the emerging neuro-symbolic synthesis.

## Cross-References

- Chapter 10 (Discrete Math, Logic, Complexity; AIIS-02-010) — the logical and complexity foundations.
- Chapter 11 (Problem Solving and Search; AIIS-03-011) — theorem proving as search over proof space.
- Chapter 13 (Rule-Based Systems; AIIS-03-013) — production systems as applied logic.
- Chapter 14 (Planning and Scheduling; AIIS-03-014) — situation calculus and planning as logical reasoning.
- Chapter 15 (Hybrid Neuro-Symbolic AI; AIIS-03-015) — neural-symbolic integration.
- Knowledge representation division — ontologies, description logics, semantic web.

## References / Further Reading

- Russell, S., & Norvig, P. (2021). *AIMA* (4th ed.), Ch. 7, 9.
- Enderton, H. B. (2001). *A Mathematical Introduction to Logic*. Academic Press.
- Robinson, J. A. (1965). "A machine-oriented logic based on the resolution principle." *JACM*, 12(1), 23–41.
- Colmerauer, A., & Roussel, P. (1993). "The birth of Prolog." *History of Programming Languages II*.
- Reiter, R. (1980). "A logic for default reasoning." *Artificial Intelligence*, 13(1–2), 81–132.
- McCarthy, J. (1980). "Circumscription — a form of non-monotonic reasoning." *Artificial Intelligence*, 13(1–2), 27–39.
- Baader, F., et al. (2017). *An Introduction to Description Logic*. Cambridge.
- Lifschitz, V. (2008). "What is answer set programming?" *AAAI*.
- Harrison, J. (2009). *Handbook of Practical Logic and Automated Reasoning*. Cambridge.
