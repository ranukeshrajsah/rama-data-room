---
domain_id: AIIS-25-131
title: AI for Mathematics — Automated Reasoning, Theorem Proving and Mathematical Discovery
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-subcorpora
keywords: [AI for mathematics, theorem proving, automated reasoning, Lean, AlphaGeometry, neural theorem proving, mathematical reasoning, conjecture generation]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/25_SPECIALIZED_SUBCORPORA/ai_for_mathematics/CH131_AI_FOR_MATHEMATICS_REASONING_SYMBOLIC_COMPUTATION_THEOREM_PROVING.md
document_type: chapter
last_reviewed: 2026-11-29
---

# AI for Mathematics — Automated Reasoning, Theorem Proving and Mathematical Discovery

## Abstract

AI for mathematics applies machine learning and AI systems to mathematical reasoning, theorem proving, conjecture generation and mathematical discovery. The field spans several approaches: *neural theorem proving* using language models to guide proof search in formal systems (Lean, Coq, Isabelle); *symbolic reasoning* with classical automated theorem provers; *LLM-based mathematical reasoning* solving competition problems (GSM8K, MATH, AIME); *autoformalization* translating informal mathematics to formal proofs; and *AI-assisted discovery* generating conjectures and constructions (FunSearch, AlphaGeometry). Landmark achievements include AlphaGeometry's IMO silver-medal-level geometry proving (Trinh et al., 2024), AlphaProof's IMO silver-medal-level performance across multiple domains (DeepMind, 2024), FunSearch's discovery of new mathematical constructions published in Nature (Romera-Paredes et al., 2024), and GPT-f's pioneering neural theorem proving (Zheng et al., 2022). The evidence base is [ESTABLISHED] for formal theorem proving in well-defined domains and for LLM performance on competition mathematics; it is [EMERGING] for research-level mathematical discovery and open conjecture resolution; and claims that AI will automate mathematical research are [CONTESTED] — current systems excel at verification and search but lack the intuition and creativity for frontier mathematics. Open problems include scaling theorem proving to research-level mathematics, evaluating genuine mathematical understanding vs. pattern-matching, autoformalization quality, and the role of AI in mathematical practice.

## Keywords

AI for mathematics, theorem proving, automated reasoning, Lean, AlphaGeometry, neural theorem proving, mathematical reasoning, conjecture generation, formal verification

## 1. Motivation and Scope

Mathematics is a natural domain for AI: it is formal, verifiable, and has clear correctness criteria — a proof is either valid or not [ESTABLISHED]. The scope spans: *theorem proving* (constructing formal proofs), *problem solving* (solving competition/textbook problems), *conjecture generation* (proposing new mathematical statements), *discovery* (finding new theorems, constructions, or counterexamples), *education* (tutoring, assessment), and *research assistance* (literature search, proof verification, collaboration) [ESTABLISHED].

Mathematics differs from other AI domains in its *rigor*: unlike natural language or images, mathematical claims have objective truth values — enabling formal verification that is impossible in most other domains [ESTABLISHED]. This makes mathematics an ideal testbed for AI reasoning capabilities and a proving ground for trustworthy AI methods [ESTABLISHED]. The field also has practical importance — mathematical reasoning underlies many AI capabilities (logic, planning, program verification) [ESTABLISHED].

## 2. Neural Theorem Proving and Formal Systems

Neural theorem proving uses neural networks to assist proof construction in formal proof assistants — Lean, Coq, Isabelle/HOL, HOL Light, Mizar [ESTABLISHED]. *GPT-f* (Zheng et al., 2022) pioneered this approach: a transformer trained on formal proofs generates proof steps, which are verified by the proof assistant — combining neural generation with symbolic verification [ESTABLISHED]. The proof assistant provides *guarantees* — every accepted proof is formally verified — while the neural network provides *guidance* through the exponential proof search space [ESTABLISHED].

Modern systems have achieved strong results: *DeepSeek-Prover* and *Goedel-Prover* achieve strong performance on miniF2F (competition-level problems); *InternLM-Math* and *Llemma* specialize in mathematical reasoning; *LeanDojo* (Yang et al., 2024) provides open infrastructure including the Lean Workbook for training and evaluation [ESTABLISHED]. *AlphaProof* (DeepMind, 2024) combines AlphaZero-style RL with Lean formalization, achieving IMO silver-medal-level performance across algebra, number theory, geometry and combinatorics [ESTABLISHED].

The key insight is the *generate-and-verify* loop: neural networks propose candidate proof steps; symbolic provers verify them — a neuro-symbolic architecture (Chapter 127; AIIS-25-127) where neural flexibility meets symbolic guarantees [ESTABLISHED].

## 3. LLM-Based Mathematical Reasoning

Beyond formal proving, LLMs solve mathematical problems through natural language reasoning [ESTABLISHED]. Benchmarks include: *GSM8K* (grade-school math word problems), *MATH* (competition mathematics across subjects), *AIME* (American Invitational Mathematics Examination), *OlympiadBench*, *FrontierMath* (research-level problems), and *miniF2F* (formal olympiad problems) [ESTABLISHED]. Modern LLMs (GPT-4, Claude, Gemini, DeepSeek-Math, Qwen-Math) achieve strong performance — solving most GSM8K problems and a significant fraction of competition problems [ESTABLISHED].

Techniques improving mathematical reasoning include: *chain-of-thought* prompting (step-by-step reasoning), *self-consistency* (generating multiple solutions and voting), *program-aided reasoning* (generating code for computation — PAL, PoT), *tool use* (calculators, code interpreters, theorem provers), and *reinforcement learning* on mathematical problems (DeepSeek-Math's GRPO, OpenAI's o-series) [ESTABLISHED]. *Process reward models* provide feedback on reasoning steps rather than just final answers, improving reliability [EMERGING].

The limitation is *reliability*: LLMs can produce plausible-looking but incorrect proofs — arithmetic errors, logical gaps, hallucinated lemmas — requiring careful verification [ESTABLISHED]. Competition performance doesn't guarantee research-level capability [CONTESTED].

## 4. Autoformalization and Proof Translation

Autoformalization translates informal mathematics (textbooks, papers, problem statements) into formal proof assistant language — enabling machine verification of human mathematics [EMERGING]. Systems like *Draft-Sketch-Prove* (Jiang et al., 2023), *COPRA* (Thakur et al., 2023), and LLM-based autoformalizers convert natural language proofs to Lean/Coq code [EMERGING]. The challenge is *semantic fidelity*: ensuring the formalization captures the intended meaning — subtle mistranslations can make proofs vacuous or wrong [CONTESTED].

Autoformalization enables: *verification of published proofs* (checking correctness), *training data generation* (converting informal proofs to formal for neural theorem proving training), and *collaboration* (formalizing conjectures for AI assistance) [EMERGING]. *Lean Workbook* and similar projects curate formalized mathematics for training and evaluation [ESTABLISHED]. The field is nascent but growing rapidly [EMERGING].

## 5. AI-Assisted Mathematical Discovery

AI systems are beginning to contribute to mathematical discovery — not just solving known problems but generating new mathematics [EMERGING]. *FunSearch* (Romera-Paredes et al., 2024, Nature) combined a pretrained LLM with evolutionary search to discover new constructions for the cap set problem and improved bin-packing algorithms — the first AI-discovered mathematical results published in a top journal [ESTABLISHED]. *AlphaGeometry* (Trinh et al., 2024, Nature) solved 25 of 30 IMO geometry problems — silver-medal level — by combining a language model with a symbolic deduction engine [ESTABLISHED]. *Conjecture generation*: LLMs can propose plausible mathematical conjectures, though most are incorrect or trivial — filtering for genuinely novel and true conjectures remains hard [CONTESTED].

*Counterexample search*: AI systems can find counterexamples to conjectures by search — e.g., finding counterexamples to graph theory conjectures, number theory patterns [EMERGING]. *Pattern discovery*: symbolic regression and ML can identify mathematical patterns in data sequences (e.g., OEIS sequences) suggesting new conjectures [EMERGING]. The boundary between "AI assists discovery" and "AI discovers" is actively debated [CONTESTED].

## 6. Mathematical Education and Tutoring

AI for mathematics education is a practical application domain [ESTABLISHED]. *Intelligent tutoring systems*: Khan Academy's Khanmigo, Carnegie Learning, ALEKS — providing personalized math tutoring with step-by-step guidance [ESTABLISHED]. *Automated grading*: grading mathematical proofs and problem solutions — challenging due to multiple valid approaches and partial credit [EMERGING]. *Problem generation*: creating practice problems at appropriate difficulty levels [ESTABLISHED]. *Hint generation*: providing progressive hints without giving away answers [ESTABLISHED]. *Misconception detection*: identifying common student errors and addressing them [EMERGING].

LLM-based tutors (ChatGPT, Claude) can explain mathematical concepts, work through problems and provide feedback — but may provide incorrect solutions or inappropriate hints, requiring careful prompting and verification [CONTESTED]. *Adaptive learning* — adjusting problem difficulty and content based on student performance — is an active research area [EMERGING].

## 7. Evaluation: Reasoning vs. Pattern-Matching

Evaluating mathematical AI requires distinguishing genuine reasoning from pattern-matching [CONTESTED]. *Benchmark performance* on GSM8K, MATH, AIME measures problem-solving but may reward memorization or pattern-matching over reasoning [CONTESTED]. *Novel problem evaluation* — problems not in training data — better tests generalization but is harder to construct [EMERGING]. *Proof verification* — formal proof assistants provide unambiguous correctness for formal mathematics [ESTABLISHED]. *Human evaluation* — mathematicians assessing proof quality, insight and elegance — captures dimensions automated metrics miss [CONTESTED].

*Contamination* is a serious concern: benchmark problems may appear in training data, inflating scores [CONTESTED]. *Adversarial evaluation* — perturbing problems to test robustness — reveals whether models reason or memorize [EMERGING]. *Compositional evaluation* — testing whether models can combine known techniques in novel ways — probes genuine reasoning [EMERGING]. The field lacks consensus on what constitutes "mathematical understanding" for AI [CONTESTED].

## 8. Limitations and Open Problems

AI for mathematics faces fundamental limitations [ESTABLISHED]. *Scaling*: proof search space grows exponentially; current systems handle competition-level but not research-level problems [ESTABLISHED]. *Verification gap*: LLM-generated proofs may contain subtle errors; formal verification is expensive [ESTABLISHED]. *Creativity*: discovering genuinely novel mathematics requires intuition and creativity beyond pattern-matching [CONTESTED]. *Context*: research mathematics requires deep background knowledge — current models lack persistent mathematical memory [ESTABLISHED]. *Evaluation*: distinguishing reasoning from pattern-matching remains unsolved [CONTESTED].

Open problems [EMERGING]: scaling theorem proving to research-level mathematics; reliable autoformalization; AI systems that can *understand* mathematical structure rather than just verify proofs; conjecture generation with high precision; and integration of AI into mathematical practice (collaboration, not replacement).

## 9. Algorithmic Details

*Neural theorem proving* typically follows a generate-and-verify loop: given a proof state (current goal and hypotheses in the proof assistant), a neural model proposes candidate tactics or proof steps; the proof assistant checks validity; the loop continues until the goal is proved or search budget exhausted [ESTABLISHED]. *Tactic prediction* — choosing which tactic (e.g., `apply`, `induction`, `ring`) to apply — is a key subtask; models are trained on successful proof traces from mathematical libraries (mathlib for Lean, Mathematical Components for Coq) [ESTABLISHED]. *Premise selection* — choosing which hypotheses to use — is another critical component, addressed by retrieval-augmented models (LeanDojo) [ESTABLISHED].

*Reinforcement learning* for theorem proving (AlphaProof-style) treats proof search as a game: the prover attempts proofs, receives reward for progress, and learns strategies through self-play — analogous to AlphaZero's approach to Go [ESTABLISHED]. *Expert iteration* alternates between neural prover generating proofs and symbolic prover verifying them, iteratively improving the neural model [ESTABLISHED].

*LLM mathematical reasoning* uses chain-of-thought prompting, self-consistency voting, and tool-augmented computation — e.g., generating Python code for arithmetic, calling calculators for exact computation, or invoking theorem provers for verification [ESTABLISHED]. *Process reward models* (PRMs) score intermediate reasoning steps, providing denser feedback than outcome-only rewards — improving reliability on multi-step problems [EMERGING]. *Verifiers* — models trained to check proof correctness — enable best-of-n selection and rejection sampling [ESTABLISHED].

## 10. Formal Systems and Proof Assistants

Formal proof assistants are the foundation of verifiable mathematics [ESTABLISHED]. *Lean 4* has become the dominant system for AI theorem proving — combining dependent type theory with practical usability; mathlib provides a vast library of formalized mathematics [ESTABLISHED]. *Coq* and *Isabelle/HOL* are established alternatives with different foundations and ecosystems [ESTABLISHED]. *HOL Light* and *Mizar* serve specialized communities [ESTABLISHED]. *Metamath* provides a minimalist foundation used for large formalization projects [ESTABLISHED].

The choice of proof assistant affects AI approaches: Lean's tactic framework and mathlib's coverage make it ideal for neural theorem proving; Coq's Ltac and mathematical components offer different trade-offs [ESTABLISHED]. *Autoformalization* targets these systems — converting informal proofs to formal language — with Lean currently the most active target [EMERGING]. The *library* problem — formalized mathematics covers only a fraction of published mathematics — limits both training data and applicability [ESTABLISHED].

## 11. Benchmarks, Datasets and Evaluation Infrastructure

Mathematical AI evaluation uses diverse benchmarks [ESTABLISHED]. *Competition benchmarks*: GSM8K (grade school), MATH (competition), AIME, AMC, OlympiadBench — testing problem-solving across difficulty levels [ESTABLISHED]. *Research-level*: FrontierMath (Epoch AI) tests frontier mathematical reasoning; miniF2F tests olympiad-level formal proving; PutnamBench tests Putnam competition problems [ESTABLISHED]. *Formal benchmarks*: miniF2F (formal olympiad problems in Lean), ProofNet (undergraduate theorems), Lean Workbook (diverse formal tasks) [ESTABLISHED]. *Educational*: datasets of student work for grading and tutoring research [ESTABLISHED].

*Contamination* is a serious concern — benchmark problems may appear in training data; LiveBench-style contamination-resistant evaluation is emerging for mathematics [CONTESTED]. *Proof verification* provides unambiguous correctness for formal tasks — the gold standard — but covers only formalized mathematics [ESTABLISHED]. *Human evaluation* by mathematicians assesses proof quality, insight and elegance — dimensions automated metrics miss [CONTESTED]. The field lacks consensus on evaluating "mathematical understanding" vs. pattern-matching [CONTESTED].

## 12. Mathematical AI in Research Practice

Mathematicians are beginning to integrate AI tools into research workflows [EMERGING]. *Literature search*: AI-powered search (Elicit, Consensus, Semantic Scholar) accelerates finding relevant papers [ESTABLISHED]. *Proof assistance*: formal verification tools check proof steps; AI suggests tactics and lemmas [ESTABLISHED]. *Exploration*: AI systems propose conjectures, explore proof strategies, and suggest approaches [EMERGING]. *Collaboration*: human-AI teams where AI handles routine verification and search while humans provide intuition and creativity [EMERGING]. *Education*: AI tutors assist students; researchers use AI to explore unfamiliar areas [ESTABLISHED].

The *role transformation* is analogous to other fields: AI handles routine tasks (verification, search, computation) while humans focus on insight, creativity and judgment [CONTESTED]. *Trust calibration* — knowing when to trust AI suggestions vs. verify independently — is critical for mathematical practice where errors propagate [CONTESTED]. The mathematical community is developing norms for AI-assisted research — disclosure requirements, verification standards [EMERGING].

## 13. Symbolic Computation and Computer Algebra Integration

AI for mathematics integrates with computer algebra systems (CAS) — Mathematica, Maple, SageMath, SymPy — which provide symbolic computation capabilities [ESTABLISHED]. *Hybrid approaches*: LLMs generate CAS code for symbolic computation; CAS results inform LLM reasoning — combining neural flexibility with symbolic exactness [ESTABLISHED]. *Symbolic regression*: discovering mathematical formulas from data (e.g., PySR, AI Feynman) — a bridge between ML and mathematical theory [ESTABLISHED]. *Numerical-symbolic integration*: using numerical methods to guide symbolic search or vice versa [ESTABLISHED].

CAS integration addresses LLM weaknesses: exact arithmetic (avoiding floating-point errors), symbolic manipulation (algebraic simplification), and theorem proving (formal verification) [ESTABLISHED]. The challenge is *interface design* — making CAS capabilities accessible to LLMs through natural language or code generation [EMERGING]. *Verified computation* — ensuring numerical results are correct within bounds — is an active area combining interval arithmetic with AI [EMERGING].

## 14. Societal and Educational Impact

AI for mathematics has significant societal implications [ESTABLISHED]. *Education*: AI tutors could democratize access to high-quality math education; automated grading could scale assessment; personalized learning could address individual needs [EMERGING]. *Workforce*: AI may automate routine mathematical work (data analysis, statistical computation) while increasing demand for mathematical reasoning skills [CONTESTED]. *Research acceleration*: AI could accelerate mathematical discovery, with implications for all sciences dependent on mathematics [EMERGING]. *Equity*: AI tools could reduce or amplify educational inequalities depending on access and design [CONTESTED].

*Mathematical literacy* remains essential — AI tools that solve problems without teaching understanding may undermine learning if not designed carefully [CONTESTED]. *Academic integrity*: AI-generated solutions raise questions about homework, exams and research attribution [CONTESTED]. The mathematical community is grappling with how to integrate AI while preserving the pedagogical and epistemic values of mathematical practice [CONTESTED].

## 15. Historical Development and Comparative Positioning

AI for mathematics has a long history: automated theorem provers (1960s–present: OTTER, Vampire, E), symbolic computation systems (Mathematica, Maple), and neural approaches (1990s–present) [HISTORICAL]. The deep-learning era brought LLMs to mathematical reasoning (2020–present); AlphaGeometry and AlphaProof marked breakthroughs in formal proving (2024) [HISTORICAL]. Classical automated theorem proving focused on *verification* (checking known proofs); modern AI adds *generation* (proposing proofs) and *discovery* (finding new mathematics) [HISTORICAL].

Comparatively, mathematics is the most *verifiable* AI domain — formal proofs provide ground truth that other domains lack [ESTABLISHED]. This makes it an ideal testbed for AI reasoning and a proving ground for trustworthy AI methods that could transfer to other domains [ESTABLISHED].

## 16. Mathematical AI Systems and Tooling

The mathematical AI ecosystem includes proof assistants, automated provers, LLM-based tools and educational platforms [ESTABLISHED]. *Proof assistants*: Lean 4 (with mathlib), Coq, Isabelle/HOL — formal verification environments [ESTABLISHED]. *Neural provers*: GPT-f, DeepSeek-Prover, Goedel-Prover, InternLM-Math, Llemma — models for automated theorem proving [ESTABLISHED]. *LLM interfaces*: ChatGPT, Claude, Gemini with mathematical reasoning capabilities; specialized math LLMs (Qwen-Math, DeepSeek-Math, NuminaMath) [ESTABLISHED]. *CAS integration*: Mathematica, Maple, SageMath, SymPy — symbolic computation [ESTABLISHED]. *Educational tools*: Khanmigo, Photomath, Symbolab, Wolfram Alpha — math tutoring and problem-solving [ESTABLISHED]. *Research tools*: Lean Workbook, miniF2F evaluation, ProofNet — formal mathematics resources [ESTABLISHED].

The tooling landscape is consolidating around Lean for formal mathematics and general LLMs for informal reasoning [EMERGING]. *Open-source* mathematical AI (DeepSeek-Prover, LeanDojo, mathlib) provides accessible infrastructure for research [ESTABLISHED]. *Commercial* tools increasingly integrate AI into mathematical workflows — Wolfram Alpha's AI features, Mathematica's AI assistant, educational platforms' adaptive tutoring [EMERGING].

## 17. Relation to Other Corpus Areas

AI for Mathematics intersects Neuro-symbolic AI (Chapter 127; AIIS-25-127 — theorem proving), Scientific AI (Chapter 126; AIIS-25-126 — mathematical discovery), Logic and Reasoning (Division 3, Chapter 12; AIIS-03-012), Foundation Models (Division 6), Agents (Chapter 128; AIIS-25-128 — math agents), and Education (Chapter 23). It is the most rigorous testbed for AI reasoning capabilities.

## 18. Synthesis and Implications for Practice

For mathematicians and educators, AI tools are most valuable as *assistants* — handling routine verification, computation, literature search, and problem generation — while humans retain responsibility for insight, creativity, and judgment [ESTABLISHED]. Formal proof assistants (Lean, Coq) provide verifiable correctness for AI-generated proofs, but autoformalization remains imperfect [EMERGING]. Educators should design AI-integrated curricula that teach mathematical understanding, not just answer-getting — the risk of outsourcing reasoning to AI is real [CONTESTED].

For researchers, the frontier is research-level theorem proving and conjecture generation — current systems handle competition-level problems but struggle with open problems requiring deep insight [EMERGING]. The generate-and-verify paradigm — neural proposal, symbolic verification — offers a template for trustworthy AI reasoning that may transfer to other domains [EMERGING].

The deepest implication is epistemic: if AI can verify proofs and generate conjectures, what constitutes mathematical *understanding*? The field may need new criteria for evaluating AI mathematical contributions — beyond correctness to insight, elegance, and explanatory power [CONTESTED].

## Conclusion / Synthesis

AI for mathematics has progressed from automated theorem proving to LLM-based reasoning and AI-assisted discovery. Its [ESTABLISHED] achievements — formal theorem proving, competition-level problem solving, FunSearch-style discovery — demonstrate that AI can contribute meaningfully to mathematics. Its [EMERGING] frontier — research-level proving, conjecture generation, autoformalization — promises deeper integration. Its [CONTESTED] question is whether AI will augment or transform mathematical practice — current evidence suggests powerful tools that enhance rather than replace human mathematicians. For the corpus, AI for mathematics represents the most rigorous domain for evaluating AI reasoning and the clearest path to verifiable AI.

Looking ahead, the most consequential trajectory is the deepening integration of neural generation with formal verification. As proof assistants grow more comprehensive and autoformalization improves, the gap between informal mathematical reasoning and machine-checkable proof will narrow — potentially enabling AI systems to contribute to research-level mathematics with verifiable correctness [EMERGING]. The mathematics community's reception will shape adoption: early evidence suggests mathematicians value AI as a tool for routine verification and exploration while guarding the creative core of the discipline [CONTESTED]. Whether AI-generated conjectures and proofs achieve recognition comparable to human discoveries — and how attribution and credit should be assigned — are questions the field has only begun to confront [CONTESTED]. For the corpus, AI for mathematics stands as the clearest demonstration that AI reasoning can be both powerful and verifiable — a combination that may prove essential for trustworthy AI across all domains.

## Cross-References

- Chapter 127 (Neuro-symbolic AI; AIIS-25-127) — theorem proving and formal reasoning
- Chapter 126 (Scientific AI; AIIS-25-126) — mathematical discovery and conjecture generation
- Chapter 12 (Logic-Based AI; AIIS-03-012) — automated theorem proving foundations
- Chapter 128 (Agentic AI; AIIS-25-128) — math-solving agents
- Chapter 131 itself integrates formal methods, neural reasoning and discovery

## References / Further Reading

- Zheng, K. et al. (2022). "GPT-f: Generative pre-trained transformer for autoformalization in Lean." arXiv:2109.00110.
- Yang, K. et al. (2024). "LeanDojo: Theorem proving with retrieval-augmented language models." NeurIPS 2024.
- Trinh, T. H. et al. (2024). "Solving olympiad geometry without human demonstrations." Nature 625, 476–482.
- Romera-Paredes, B. et al. (2024). "Mathematical discoveries from program search with large language models." Nature 625, 468–475.
- Cobbe, K. et al. (2021). "Training verifiers to solve math word problems." arXiv:2110.14168.
- Hendrycks, D. et al. (2021). "Measuring mathematical problem solving with the MATH dataset." NeurIPS 2021.
- Shao, Z. et al. (2024). "DeepSeekMath: Pushing the limits of mathematical reasoning in open language models." arXiv:2402.03300.
- Glazer, E. et al. (2024). "FrontierMath: A benchmark for evaluating advanced mathematical reasoning in AI." Epoch AI.
- Jiang, A. Q. et al. (2023). "Draft, sketch, and prove: Guiding formal theorem provers with informal proofs." ICLR 2023.
- Thakur, R. et al. (2023). "Autoformalization with large language models." NeurIPS 2023.
- Polu, S. & Sutskever, I. (2020). "Generative language modeling for automated theorem proving." arXiv:2009.03393.
- Lample, G. et al. (2022). "Hypertree proof search for neural theorem proving." NeurIPS 2022.
- Wu, Y. et al. (2024). "InternLM-Math: Open math large language models toward verifiable reasoning." arXiv:2402.06332.
- Azerbayev, Z. et al. (2024). "Llemma: An open language model for mathematics." arXiv:2310.10631.
- DeepMind (2024). "AI achieves silver-medal standard solving International Mathematical Olympiad problems." deepmind.google.
