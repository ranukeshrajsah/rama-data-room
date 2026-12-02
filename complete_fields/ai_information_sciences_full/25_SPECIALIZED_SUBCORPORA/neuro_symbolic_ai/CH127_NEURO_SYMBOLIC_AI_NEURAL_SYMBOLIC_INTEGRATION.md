---
domain_id: AIIS-25-127
title: Neuro-Symbolic AI — Integrating Neural Networks and Symbolic Reasoning
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-subcorpora
keywords: [neuro-symbolic AI, neural-symbolic integration, differentiable logic, neural theorem proving, knowledge injection, logic-augmented networks, program-aided reasoning]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/25_SPECIALIZED_SUBCORPORA/neuro_symbolic_ai/CH127_NEURO_SYMBOLIC_AI_NEURAL_SYMBOLIC_INTEGRATION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Neuro-Symbolic AI — Integrating Neural Networks and Symbolic Reasoning

## Abstract

Neuro-symbolic AI seeks to combine the strengths of neural networks (learning from data, pattern recognition, generalization) with symbolic AI (explicit reasoning, logical guarantees, interpretability, compositionality). The motivation is that pure neural systems excel at perception but struggle with systematic reasoning, extrapolation and verifiability; pure symbolic systems excel at reasoning but struggle with perception, learning and scaling to noisy real-world data. Neuro-symbolic approaches span a spectrum from *knowledge injection* (embedding symbolic knowledge into neural architectures) to *differentiable reasoning* (making symbolic operations differentiable for end-to-end learning) to *neural-symbolic loops* (neural components proposing, symbolic components verifying). Key methods include logic tensor networks, DeepProbLog, neural theorem provers, differentiable inductive logic programming, logic-augmented transformers, and the modern convergence with LLMs (retrieval-augmented reasoning, program-aided language models, self-verification). The evidence base is [ESTABLISHED] for specific hybrid tasks (visual question answering with knowledge, theorem proving in formal systems); it is [EMERGING] for general-purpose neuro-symbolic reasoning and [CONTESTED] on whether current LLM-based approaches constitute genuine neuro-symbolic integration or merely symbolic scaffolding around neural generation. Open problems include scaling symbolic reasoning to real-world complexity, learning symbolic representations from data, and evaluating whether hybrid systems reason or merely pattern-match.

## Keywords

neuro-symbolic AI, neural-symbolic integration, differentiable logic, neural theorem proving, knowledge graphs, logic-augmented transformers, program-aided reasoning, LLM reasoning

## 1. Motivation: The Complementarity Thesis

The neuro-symbolic thesis rests on complementary strengths [ESTABLISHED]. Neural networks learn representations from data, handle noisy inputs, generalize statistically and scale to large datasets — but they are opaque, struggle with systematic reasoning (e.g., counting, multi-hop deduction), can fail on out-of-distribution inputs, and lack verifiable guarantees [ESTABLISHED]. Symbolic systems (logic programming, theorem provers, knowledge graphs) provide explicit reasoning, logical consistency, interpretability and compositionality — but require hand-crafted knowledge, struggle with perception and noisy data, and don't learn from examples [ESTABLISHED].

The classical AI debate — symbolic vs. connectionist — was framed as either/or; neuro-symbolic AI reframes it as *integration*: use neural components for perception and learning, symbolic components for reasoning and verification [ESTABLISHED]. The goal is systems that perceive (neural), reason (symbolic), learn (neural), and verify (symbolic) — combining strengths while mitigating weaknesses [ESTABLISHED]. This is not a new idea — attempts date to the 1980s (KBANN, Towell & Shavlik, 1994) — but modern deep learning and LLMs have revived it with new tools [HISTORICAL].

## 2. Taxonomy of Neuro-Symbolic Approaches

Neuro-symbolic methods span a spectrum [ESTABLISHED]. *Knowledge injection*: embedding symbolic knowledge into neural networks — e.g., KBANN (Towell & Shavlik, 1994) refining rule networks with backprop; Logic Tensor Networks (Serafini & Garcez, 2016) grounding first-order logic in neural embeddings; semantic loss (Xu et al., 2018) training networks to satisfy logical constraints [ESTABLISHED]. *Differentiable reasoning*: making symbolic operations differentiable — DeepProbLog (Manhaeve et al., 2018) combining probabilistic logic programming with neural predicates; Neural Theorem Provers; ∂ILP (Evans & Grefenstette, 2018) differentiable inductive logic programming [ESTABLISHED]. *Neural theorem proving*: using neural networks to guide symbolic provers — GPT-f (Zheng et al., 2022), LeanDojo (Yang et al., 2024) [ESTABLISHED]. *Logic-augmented transformers*: augmenting transformers with symbolic modules — e.g., LAT (Olausson et al., 2023) for logical reasoning; Logic-LM (Pan et al., 2023) translating problems to logic for solvers [ESTABLISHED]. *Program-aided LLMs*: using LLMs to generate code/symbolic plans executed by interpreters — PAL (Gao et al., 2023), Program-of-Thoughts (Chen et al., 2022) [ESTABLISHED].

A useful taxonomy (from Marra et al., 2023) classifies by *where* the symbolic component sits: neural networks with symbolic loss functions, symbolic systems with neural components, or tight interleaving where neural and symbolic components alternate [ESTABLISHED].

## 3. Knowledge Injection and Neural-Symbolic Learning

Knowledge injection embeds symbolic knowledge (rules, constraints, ontologies) into neural training. *Semantic loss* (Xu et al., 2018) adds a loss term penalizing outputs that violate logical constraints — e.g., ensuring mutually exclusive classifications stay exclusive [ESTABLISHED]. *Logic Tensor Networks* (LTN; Serafini & Garcez, 2016) represent logical formulas as real-valued functions over neural embeddings, enabling end-to-end training with logical constraints [ESTABLISHED]. *DeepProbLog* (Manhaeve et al., 2018) extends ProbLog probabilistic logic programming with neural predicates — neural networks compute probabilities for atomic facts, logical rules combine them [ESTABLISHED]. *Neural Theorem Provers* (Rocktäschel & Riedel, 2017) use neural networks to guide proof search in formal systems [ESTABLISHED].

These methods show [ESTABLISHED] that injecting symbolic knowledge improves data efficiency, generalization and constraint satisfaction — particularly valuable when training data is scarce or constraints are known (e.g., physical laws, grammatical rules, safety constraints) [ESTABLISHED]. The limitation is that knowledge must be formalized — a bottleneck when knowledge is tacit or informal [CONTESTED].

## 4. Differentiable Reasoning and Inductive Logic Programming

Making symbolic reasoning differentiable enables end-to-end learning of both neural representations and symbolic rules. *∂ILP* (Evans & Grefenstette, 2018) learns first-order logic rules from examples by relaxing the discrete rule-search space into continuous optimization — successfully learning relational rules for graph reasoning tasks [ESTABLISHED]. *Neural LP* (Yang et al., 2017) and *Neural Theorem Provers* similarly relax logical inference into differentiable operations [ESTABLISHED]. *∂ILP* and related methods face challenges scaling to complex rule sets and noisy data [EMERGING].

*Inductive logic programming* (ILP) — learning logical rules from examples — has been neuro-symbolically enhanced: ∂ILP, NeuralLP, and differentiable versions of FOIL and Progol [ESTABLISHED]. These methods bridge the gap between statistical learning (which generalizes but doesn't explain) and symbolic learning (which explains but doesn't scale) [ESTABLISHED]. Recent work on *neural program induction* extends this to learning programs — e.g., DreamCoder (Ellis et al., 2021) learning libraries of reusable programs through wake-sleep learning [ESTABLISHED].

## 5. Logic-Augmented Language Models and Program-Aided Reasoning

The modern neuro-symbolic frontier is the integration of LLMs with symbolic tools. *Program-aided language models* (PAL; Gao et al., 2023) prompt LLMs to generate code that solves reasoning problems — offloading computation to a Python interpreter rather than asking the LLM to compute in its head; this dramatically improves math word problem accuracy [ESTABLISHED]. *Program-of-Thoughts* (Chen et al., 2022) similarly uses code as intermediate reasoning steps [ESTABLISHED]. *Logic-LM* (Pan et al., 2023) translates natural language problems into formal logic, solves with a logic engine, and translates back — achieving near-perfect accuracy on logical reasoning benchmarks by delegating reasoning to symbolic solvers [ESTABLISHED].

*Self-verification* and *self-consistency* (Wang et al., 2023) have LLMs generate multiple reasoning chains and vote/select the most consistent — a form of neural-symbolic ensemble where consistency serves as a symbolic check [ESTABLISHED]. *Tree of Thoughts* (Yao et al., 2023) explores multiple reasoning paths with backtracking — a search procedure over neural generations [ESTABLISHED]. *Tool use* more broadly (Chapter 53; AIIS-10-053) embeds LLMs in environments with symbolic tools (calculators, databases, code executors, theorem provers) — a practical neuro-symbolic architecture [ESTABLISHED].

## 6. Neural Theorem Proving and Formal Mathematics

Neural theorem proving uses neural networks to assist formal proof construction in systems like Lean, Coq and Isabelle [ESTABLISHED]. *GPT-f* (Zheng et al., 2022) pioneered this: a transformer trained on formal proofs generates proof steps, verified by the proof assistant — combining neural generation with symbolic verification [ESTABLISHED]. *LeanDojo* (Yang et al., 2024) provides open infrastructure (data, models, environment) for neural theorem proving in Lean [ESTABLISHED]. Recent systems (e.g., DeepSeek-Prover, Goedel-Prover, AlphaProof) achieve strong performance on formal benchmarks (miniF2F, PutnamBench) [EMERGING].

The neuro-symbolic insight is that neural networks excel at *proposing* candidate proof steps while symbolic provers excel at *verifying* them — a natural division of labor [ESTABLISHED]. This "generate-and-verify" loop is a template for trustworthy AI: neural flexibility + symbolic guarantees [EMERGING]. The limitation is that proof search space grows exponentially, and neural guidance is imperfect [EMERGING].

## 7. Neuro-Symbolic for Perception and Reasoning

Early neuro-symbolic successes combined neural perception with symbolic reasoning: visual question answering systems using scene graphs, neural captioning with logical constraints, and neural-symbolic models for visual reasoning (e.g., NS-VQA, Yi et al., 2018) [ESTABLISHED]. Knowledge graph reasoning (Chapter 48; AIIS-09-048) combined with neural embeddings (TransE, ComplEx) is a major neuro-symbolic area — neural methods learn embeddings while symbolic logic performs multi-hop inference [ESTABLISHED]. *Neural-symbolic commonsense reasoning* (e.g., KRISP, Oltramari et al.) integrates knowledge graphs with neural representations for commonsense inference [ESTABLISHED].

For robotics, neuro-symbolic approaches combine learned perception/policies with symbolic task planning — e.g., SayCan (Ahn et al., 2022) uses LLMs for high-level planning with learned affordances for grounding; Code as Policies (Liang et al., 2022) generates robot control code [ESTABLISHED]. These are detailed in the AI-for-Robotics chapter (Chapter 132; AIIS-25-132) [ESTABLISHED].

## 8. Evaluation: Do Hybrid Systems Actually Reason?

Evaluating neuro-symbolic systems is challenging [CONTESTED]. *Task performance* (accuracy on reasoning benchmarks) is necessary but doesn't distinguish genuine reasoning from sophisticated pattern-matching [CONTESTED]. *Compositionality tests* — evaluating on novel combinations of known concepts — probe systematic generalization [EMERGING]. *Robustness tests* — perturbing inputs to check logical consistency — probe whether systems respect constraints [EMERGING]. *Verification rates* — for theorem proving, the proof assistant's acceptance is a gold standard; for other tasks, formal verification is rare [ESTABLISHED].

A key [CONTESTED] finding is that many "reasoning" benchmarks can be solved by pattern-matching without genuine logical inference — e.g., LLMs may answer logical puzzles correctly on benchmarks but fail on systematically perturbed versions [ESTABLISHED]. The neuro-symbolic promise is that symbolic components provide *guarantees* — but only if the neural components correctly interface with them [CONTESTED].

## 9. Limitations and Open Problems

Neuro-symbolic AI faces fundamental challenges [ESTABLISHED]. *Interface problem*: neural representations (continuous, distributed) and symbolic representations (discrete, compositional) are hard to align — converting between them loses information or requires hand-engineering [CONTESTED]. *Scalability*: symbolic reasoning is computationally expensive; neural guidance helps but doesn't eliminate exponential search [ESTABLISHED]. *Learning*: end-to-end learning of both neural and symbolic components is difficult — symbolic components are often non-differentiable, requiring relaxations or alternating optimization [ESTABLISHED]. *Knowledge acquisition*: symbolic knowledge must come from somewhere — manual encoding doesn't scale; learning it from data is the ILP problem, itself hard [CONTESTED]. *Evaluation*: distinguishing genuine reasoning from pattern-matching remains unsolved [CONTESTED].

Open problems [EMERGING]: scalable neuro-symbolic reasoning for real-world complexity; learning symbolic representations from raw data; integrating neuro-symbolic methods with foundation models at scale; formal verification of neural components; and benchmarks that truly require compositional reasoning rather than pattern-matching.

## 10. Algorithmic Details

*Semantic loss* (Xu et al., 2018) computes the probability that a neural network's output satisfies a logical formula, and penalizes violation. For a formula like $A \oplus B$ (exclusive or) over output probabilities $p_A, p_B$, the semantic loss is $-\log P(\text{formula satisfied})$, computed by enumerating satisfying assignments weighted by their probabilities — differentiable but exponential in formula size, motivating approximations (e.g., for specific formula classes) [ESTABLISHED].

*DeepProbLog* extends ProbLog: neural predicates $n_i$ output probabilities for atoms; logical rules define a distribution over proofs; the probability of a query is the sum over proofs weighted by predicate probabilities — differentiable end-to-end [ESTABLISHED]. Example: predicting that "bird(X) ∧ can_fly(X) → flies(X)" where neural networks predict bird(X) and can_fly(X) from images [ESTABLISHED].

*Logic Tensor Networks* ground first-order logic in real-valued semantics: predicates become functions $P: \mathbb{R}^n \to [0,1]$ implemented by neural networks; logical connectives become fuzzy/real-valued operations (e.g., $t$-norms); formulas become real-valued functions optimized by gradient descent [ESTABLISHED]. LTN learns both the grounding (what entities satisfy predicates) and the axioms (logical constraints) simultaneously [ESTABLISHED].

*Program-aided reasoning* (PAL, PoT) treats code execution as the symbolic component: the LLM generates Python code solving the problem; the interpreter executes it; errors trigger regeneration — a generate-execute-repair loop that grounds reasoning in verifiable computation [ESTABLISHED].

## 11. Applications and Case Studies

Neuro-symbolic methods have been applied across domains [ESTABLISHED]. *Visual reasoning*: NS-VQA and similar systems combine detected objects (neural) with logical queries (symbolic) for compositional VQA; neural-symbolic scene graph methods improve captioning and VQA [ESTABLISHED]. *Knowledge graph reasoning*: neural embeddings (TransE, ComplEx, RotatE) learn entity/relation representations while logical rules perform multi-hop inference — hybrid systems like DRUM and NeuralLP combine both [ESTABLISHED]. *Mathematical reasoning*: neural theorem provers and LLM+solver systems (LeanDojo, AlphaGeometry, Logic-LM) achieve strong formal reasoning [ESTABLISHED]. *Scientific discovery*: neuro-symbolic systems for hypothesis generation combine learned patterns with logical constraints from domain knowledge [EMERGING]. *Robotics*: SayCan, Code as Policies, and LLM task planners ground language in physical affordances via symbolic action representations [ESTABLISHED]. *Healthcare*: clinical decision support combining learned risk models with clinical guidelines encoded as rules [EMERGING].

## 12. Benchmarks and Evaluation Infrastructure

Neuro-symbolic evaluation uses diverse benchmarks [ESTABLISHED]. *Logical reasoning*: ProofWriter, CLUTRR, bAbI tasks, FOLIO, ProofNet — testing compositional logical inference [ESTABLISHED]. *Visual reasoning*: CLEVR, GQA, VQA-CP — testing compositional visual question answering [ESTABLISHED]. *Mathematical reasoning*: GSM8K, MATH, miniF2F, PutnamBench — testing arithmetic, algebra and formal proving [ESTABLISHED]. *Knowledge graph reasoning*: FB15k, WN18, CoDEx — testing multi-hop inference over knowledge graphs [ESTABLISHED]. *Program synthesis*: HumanEval, MBPP, SWE-bench — testing code generation and execution [ESTABLISHED].

A persistent issue is *benchmark gaming*: systems may exploit dataset artifacts rather than learn genuine reasoning — e.g., memorizing answer patterns in bAbI or exploiting statistical regularities in CLEVR [CONTESTED]. OOD and compositional splits (e.g., CLEVR-CoGen, SCAN) better test systematic generalization [ESTABLISHED]. For theorem proving, formal verification provides unambiguous correctness — the gold standard for neuro-symbolic evaluation [ESTABLISHED].

## 13. The LLM Question: Genuine Integration or Scaffolding?

A central [CONTESTED] debate is whether modern LLM+tool systems constitute "neuro-symbolic AI" in the classical sense. Classical neuro-symbolic aims for *tight integration* — neural and symbolic components interleaved within a unified architecture, with symbolic operations differentiable or neural components guiding symbolic search. Modern LLM systems often use *loose coupling* — LLMs generate text/code that external symbolic tools execute, with minimal architectural integration [CONTESTED].

Arguments for "genuine" neuro-symbolic: LLMs provide neural perception/learning; tools provide symbolic reasoning/verification; the loop is iterative and bidirectional — matching the neuro-symbolic vision functionally if not architecturally [EMERGING]. Arguments against: LLMs don't *learn* symbolic rules; they pattern-match over vast text corpora; symbolic tools are black-box executors rather than integrated reasoning components; the system's "reasoning" is the LLM's, not a hybrid [CONTESTED].

The resolution may be that the distinction matters less than outcomes: if LLM+tools achieve reliable reasoning, the architectural label is secondary [CONTESTED]. However, for *trustworthy* AI, the distinction matters — systems with verifiable symbolic components offer guarantees that pure neural systems cannot [EMERGING].

## 14. Historical Development and Comparative Positioning

Neuro-symbolic AI has a long history: KBANN (Towell & Shavlik, 1994) was an early attempt; the 1990s–2000s saw logic-based neural networks, inductive logic programming and neural-symbolic learning; the 2010s brought differentiable logic (DeepProbLog, ∂ILP) and neural theorem proving; the 2020s brought LLM-based neuro-symbolic integration (PAL, Logic-LM, tool use) [HISTORICAL]. The field has cyclical interest — symbolic AI declined in the 1990s–2000s as neural nets rose, then neuro-symbolic emerged as a synthesis [HISTORICAL].

Comparatively, neuro-symbolic sits between pure neural (flexible, opaque) and pure symbolic (rigid, interpretable) — offering a middle ground [ESTABLISHED]. The modern LLM era has shifted the balance: LLMs are so capable at language that "neuro-symbolic" often means "LLM + tools" rather than deep architectural integration [CONTESTED]. Whether this constitutes genuine neuro-symbolic AI or a new paradigm (LLM orchestration) is debated [CONTESTED].

## 15. Neuro-Symbolic for Safety and Trustworthy AI

Neuro-symbolic methods are increasingly relevant to AI safety and trustworthiness [EMERGING]. *Verified reasoning*: theorem provers and formal methods can verify neural network properties (e.g., robustness, fairness) — a neuro-symbolic approach to assurance [ESTABLISHED]. *Constrained generation*: enforcing logical/physical constraints during generation prevents impossible outputs — e.g., ensuring generated molecules are chemically valid, or robot plans respect physical laws [ESTABLISHED]. *Explainability*: symbolic components provide interpretable reasoning traces — the "why" behind neural predictions when mediated through logical rules [ESTABLISHED]. *Adversarial robustness*: symbolic constraints can act as invariants — outputs violating known rules are rejected regardless of neural confidence [EMERGING].

For foundation models, neuro-symbolic approaches offer paths to *grounded* generation — anchoring outputs in verifiable knowledge (knowledge graphs, formal systems, databases) rather than parametric memory alone [EMERGING]. Retrieval-augmented generation (RAG) is a primitive neuro-symbolic method — neural retrieval + symbolic database lookup + neural generation [ESTABLISHED]. The deeper vision is *neuro-symbolic foundation models* — pretrained systems with explicit symbolic reasoning modules, combining the scale of neural learning with the guarantees of symbolic reasoning [HYPOTHESIS].

## 16. Relation to Other Corpus Areas

Neuro-symbolic AI intersects Classical Symbolic AI (Division 3, Chapter 15; AIIS-03-015), Knowledge Representation (Chapter 47; AIIS-09-047), Deep Learning (Division 5), Foundation Models (Division 6), Agents (Chapter 53; AIIS-10-053), and Causal AI (Chapter 122; AIIS-25-122). It is the bridge between statistical learning and symbolic reasoning.

## 17. Synthesis and Implications for Practice

For practitioners, neuro-symbolic methods are most valuable where constraints are known and verifiable — mathematical reasoning, code generation, physical laws, safety constraints [ESTABLISHED]. Teams should prefer architectures that separate neural perception from symbolic verification — the generate-and-verify pattern provides reliability that pure neural systems lack [ESTABLISHED]. Tool-augmented LLMs (calculators, code interpreters, theorem provers, databases) offer practical neuro-symbolic benefits without architectural complexity [ESTABLISHED].

For researchers, the open problems are fundamental: the interface between neural and symbolic representations, scalable differentiable reasoning, and learning symbolic structure from data [EMERGING]. The LLM era has shifted the practical landscape — tool use and retrieval provide "good enough" neuro-symbolic benefits for many applications, while deep architectural integration remains a research frontier [CONTESTED].

The deeper implication is epistemic: neuro-symbolic AI offers a path toward *verifiable* intelligence — systems whose reasoning can be checked against formal guarantees rather than trusted on statistical grounds [EMERGING]. Whether this path leads to genuinely more trustworthy AI or remains a niche approach depends on whether verification scales to real-world complexity [HYPOTHESIS].

## Conclusion / Synthesis

Neuro-symbolic AI pursues a compelling synthesis: neural networks for learning and perception, symbolic systems for reasoning and verification. Its [ESTABLISHED] successes — knowledge injection, differentiable reasoning, neural theorem proving, program-aided LLMs — demonstrate that hybrid approaches can outperform pure neural or pure symbolic methods on specific tasks. Its [EMERGING] frontier is integrating these approaches with foundation models at scale. Its [CONTESTED] question is whether current LLM+tool architectures constitute genuine neuro-symbolic reasoning or sophisticated orchestration — and whether the field's original vision (learned symbolic representations) will be realized or bypassed by ever-more-capable neural systems. For the corpus, neuro-symbolic AI is essential for understanding the path toward trustworthy, interpretable and verifiable AI.

## Cross-References

- Chapter 15 (Constraint Reasoning and Neuro-Symbolic; AIIS-03-015) — classical neuro-symbolic foundations
- Chapter 47 (Ontologies and Semantic Web; AIIS-09-047) — symbolic knowledge representation
- Chapter 53 (Tool-Using Agents; AIIS-10-053) — LLM + tools as practical neuro-symbolic
- Chapter 121 (Explainable AI; AIIS-25-121) — interpretability and verification
- Chapter 131 (AI for Mathematics; AIIS-25-131) — neural theorem proving
- Chapter 122 (Causal AI; AIIS-25-122) — causal reasoning and symbolic methods

## References / Further Reading

- Towell, G. G. & Shavlik, J. W. (1994). "Knowledge-based artificial neural networks." Artificial Intelligence 70(1–2), 119–165.
- Serafini, L. & Garcez, A. d'Avila (2016). "Logic Tensor Networks: Deep learning and logical reasoning from data and knowledge." arXiv:1606.04422.
- Manhaeve, R. et al. (2018). "DeepProbLog: Neural probabilistic logic programming." NeurIPS 2018.
- Evans, R. & Grefenstette, E. (2018). "Learning explanatory rules from noisy data." JAIR 61, 1–64.
- Rocktäschel, T. & Riedel, S. (2017). "End-to-end differentiable proving." NeurIPS 2017.
- Yang, F., Yang, Z. & Cohen, W. W. (2017). "Differentiable learning of logical rules for knowledge base reasoning." NeurIPS 2017.
- Yang, K. et al. (2024). "LeanDojo: Theorem proving with retrieval-augmented language models." NeurIPS 2024.
- Zheng, K. et al. (2022). "GPT-f: Generative pre-trained transformer for autoformalization in Lean." arXiv:2109.00110.
- Gao, L. et al. (2023). "PAL: Program-aided language models." ICML 2023.
- Chen, W. et al. (2022). "Program of Thoughts prompting: Disentangling computation from reasoning." NeurIPS 2023.
- Pan, L. et al. (2023). "Logic-LM: Empowering large language models with symbolic solvers for faithful logical reasoning." EMNLP 2023.
- Olausson, T. X. et al. (2023). "LINC: A neurosymbolic approach for logical reasoning by combining language models with first-order logic provers." EMNLP 2023.
- Marra, G. et al. (2023). "The neuro-symbolic concept reader: Scaling to large knowledge bases." ICLR 2023.
- Yi, K. et al. (2018). "Neural-symbolic VQA: Disentangling reasoning from vision and language understanding." NeurIPS 2018.
- Ahn, M. et al. (2022). "Do as I can, not as I say: Grounding language in robotic affordances." CoRL 2022.
- Ellis, K. et al. (2021). "DreamCoder: Growing generalizable, interpretable knowledge with wake-sleep Bayesian program learning." PLDI 2021.
- Wang, X. et al. (2023). "Self-consistency improves chain of thought reasoning in language models." ICLR 2023.
