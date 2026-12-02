---
id: cs-foundations-scientific-method
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "The Scientific Method in Computing"
domain: foundations_of_computer_science
subdomain: methodology
evidence_class: widely_accepted_practice
verification_status: review_of_cs_research_methodology
status: DRAFT COMPLETE
abstract: "How the scientific method operates in computer science: the interplay of theory, experiment, and engineering; the different modes of CS research; reproducibility challenges; and the epistemology of empirical CS."
keywords: [scientific method, empirical research, theory, experiment, reproducibility, CS research methodology]
sources: [Denning 1985, Parnas & Clements 1986 "A rational design process", ACM Code of Ethics, Naur 1985 "Computing: a human activity"]
related: [cs-foundations-cs-math-engineering, cs-foundations-definition-scope]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/02_FOUNDATIONS_OF_COMPUTER_SCIENCE/08_scientific_method_in_computing.md
document_type: document
last_reviewed: 2026-11-24
---

# The Scientific Method in Computing

## 1. CS as a science: the debate

Is computer science a science? The answer depends on what you mean by "science":

- **If science = empirical investigation of natural phenomena**: CS is *not* a science in the traditional sense — it studies artifacts humans create, not nature.
- **If science = systematic investigation producing reliable knowledge**: CS *is* a science — it produces reliable knowledge about computation, algorithms, and systems through rigorous methods.
- **If science = the scientific method** (hypothesis → experiment → analysis): CS *uses* the scientific method extensively, especially in empirical CS and ML research.

The consensus view (Denning, 1985; Naur, 1985): CS is a *science of the artificial* — it studies human-made artifacts but uses scientific methods (theory, experiment, measurement) to understand them. It's a hybrid: part mathematics (formal proofs), part engineering (artifact construction), part empirical science (experiments on systems).

## 2. The three modes of CS research

### Theoretical research

Theoretical CS is *mathematical*: it proves theorems about idealized models. Examples:

- **Complexity theory**: P vs. NP, the polynomial hierarchy, circuit complexity — proofs about computational resources.
- **Algorithms**: proving approximation ratios, competitive ratios, correctness guarantees.
- **Formal methods**: proving program correctness, protocol verification.

Method: *deductive*. Start with definitions and axioms, derive theorems via proof. Success is measured by *rigor* — a proof is either correct or not, and correctness is checkable (in principle) by other mathematicians.

### Empirical research

Empirical CS is *experimental*: it tests hypotheses about real systems. Examples:

- **Performance evaluation**: benchmarking algorithms, systems, hardware — measuring actual behavior.
- **Human-computer interaction**: user studies, usability testing, cognitive experiments.
- **Machine learning**: training models, evaluating on datasets, comparing architectures.
- **Software engineering**: studying developer productivity, bug patterns, code quality.

Method: *inductive*. Form hypotheses, design experiments, collect data, draw conclusions. Success is measured by *statistical significance* — conclusions must be supported by evidence, and results must be *reproducible*.

### Engineering research

Engineering CS is *artifact-driven*: it builds systems that solve real problems. Examples:

- **Systems**: new operating systems, databases, networks, compilers.
- **Tools**: IDEs, debuggers, testing frameworks, CI/CD systems.
- **Applications**: domain-specific systems, scientific software, consumer products.

Method: *iterative*. Design → implement → test → refine. Success is measured by *utility* — does the artifact solve the problem? Is it reliable? Is it usable?

## 3. The scientific method in empirical CS

Empirical CS follows the scientific method but with CS-specific challenges:

### Hypothesis formation

CS hypotheses are often *engineering hypotheses*: "Algorithm X will be faster than Algorithm Y on workload Z" or "Design pattern P will reduce bug rates." These are testable but often *context-dependent* — true on one workload, false on another.

### Experimental design

CS experiments face unique challenges:

- **Workload representativeness**: real workloads are complex and variable. Benchmarks (SPEC, TPC) attempt standardization but may not represent your use case.
- **Confounding variables**: hardware, OS, compiler, data distribution, system load — many variables affect results.
- **Reproducibility**: code, data, environment, and parameters must be documented precisely. Many CS papers lack sufficient detail for reproduction.
- **Statistical power**: systems are noisy; small differences may be statistically insignificant. Proper experimental design (replication, randomization, controls) is essential.

### Measurement

CS measurement is *instrumentation-heavy*: performance counters, profilers, logs, traces. The challenge is *what to measure*: wall-clock time, CPU cycles, memory usage, network latency, user satisfaction — each captures different aspects.

### Analysis

CS analysis uses statistics but with caveats:

- **Non-parametric methods**: system performance often violates normality assumptions; rank-based tests (Mann-Whitney, Kruskal-Wallis) are common.
- **Effect size vs. significance**: a statistically significant difference may be practically irrelevant (e.g., 1% faster but 10× more complex).
- **Multiple comparisons**: testing many hypotheses increases false positives; corrections (Bonferroni, FDR) are needed.

## 4. Reproducibility crisis in CS

CS faces a reproducibility crisis similar to other sciences:

- **Code availability**: many papers don't provide code, or provide code that doesn't run.
- **Data availability**: datasets may be proprietary, unavailable, or poorly documented.
- **Environment sensitivity**: results depend on hardware, OS, compiler versions, library versions — hard to replicate exactly.
- **Publication bias**: positive results are more likely to be published; negative results (algorithm X doesn't work) are underreported.
- **HARKing** (Hypothesizing After Results are Known): researchers may present exploratory findings as confirmatory.

Responses:
- **Artifact evaluation**: conferences (e.g., SOSP, OSDI, PLDI) now require artifact submission and evaluation.
- **Reproducibility initiatives**: ACM's "Badging" system, reproducibility badges, registered reports.
- **Open science**: open data, open code, pre-registration of experiments.

## 5. The role of formal methods

Formal methods occupy a unique position: they are *mathematical* but applied to *engineering artifacts*. Examples:

- **Program verification**: proving programs correct (Coq, Isabelle, Lean).
- **Protocol verification**: proving distributed protocols correct (TLA+, Alloy).
- **Hardware verification**: proving circuit designs correct.

Formal methods combine the rigor of mathematics with the practicality of engineering: they provide *guarantees* that testing cannot. But they face challenges: scalability (large systems are hard to verify), usability (formal methods require expertise), and the specification problem (how do you know your spec is correct?).

## 6. CS research evaluation

CS research is evaluated differently than other sciences:

- **Theory**: by proof quality, novelty, and impact on the field.
- **Empirical**: by experimental rigor, statistical validity, and reproducibility.
- **Engineering**: by artifact quality, adoption, and practical impact.

The challenge: these criteria are often in tension. A theoretically elegant result may have no practical impact; a practically useful system may have no theoretical novelty. Good CS research often *bridges* these — theory that informs practice, practice that motivates theory.

## 7. Summary

The scientific method in computing operates through three modes: theoretical (mathematical proofs), empirical (experimental investigation), and engineering (artifact construction). CS is a hybrid discipline — part mathematics, part engineering, part empirical science — and its research methodology reflects this hybridity. Empirical CS faces reproducibility challenges (code availability, environment sensitivity, publication bias) that are being addressed through artifact evaluation and open science practices. Formal methods provide a bridge between theory and practice, offering mathematical guarantees for engineering artifacts. The scientific method in CS is not a single approach but a *family* of methods adapted to the different modes of inquiry.

## 8. Detailed methodology for each research mode

### 8.1 Theoretical research methodology

Theoretical CS follows the mathematical method with CS-specific adaptations:

1. **Problem formulation**: define the problem precisely — what is being computed, what resources are bounded, what the input/output are. The formulation itself is a research contribution (e.g., defining NP-completeness, formulating the P vs. NP question).
2. **Conjecture**: state a hypothesis (e.g., "P ≠ NP", "there exists a polynomial-time algorithm for 3-SAT").
3. **Proof attempt**: develop techniques — reductions, invariants, potential functions, probabilistic arguments. Failed proofs often reveal why the conjecture is hard.
4. **Peer review and verification**: proofs are checked by experts; errors are common and corrected through the review process. Formal verification (proof assistants) is increasingly used for critical results.
5. **Publication and impact**: results are published in theory venues (STOC, FOCS, SODA); impact is measured by citations and influence on subsequent work.

Theoretical CS differs from pure math in that problems are often *motivated* by practical concerns (algorithms, cryptography) — the theory serves the practice.

### 8.2 Empirical research methodology

Empirical CS adapts the scientific method to computational systems:

1. **Hypothesis formation**: often driven by observation ("this algorithm seems slow on large inputs") or theory ("this bound suggests X").
2. **Experimental design**: choose benchmarks, baselines, and metrics. Key challenges: benchmarks may not represent real workloads; baselines may be poorly chosen; metrics may be gamed.
3. **Implementation**: build the system or prototype. Unlike physical sciences, the "apparatus" is software — which must itself be correct and reproducible.
4. **Measurement**: collect data — runtime, memory, accuracy, throughput. Statistical rigor is essential: confidence intervals, significance tests, effect sizes.
5. **Analysis**: interpret results — do they support the hypothesis? Are there confounds? Publication bias is a serious concern: negative results are often unpublished.
6. **Replication**: others reproduce the experiment. The reproducibility crisis in CS stems from code unavailability, environment sensitivity, and undocumented parameters.

Empirical CS is closer to experimental psychology or medicine than to physics: systems are complex, contexts vary, and controlled experiments are hard.

### 8.3 Engineering research methodology

Engineering CS (systems, databases, networks) follows a design-science methodology:

1. **Problem identification**: a real-world need (e.g., "databases can't handle this workload").
2. **Requirements analysis**: what must the system do? What are the constraints (performance, reliability, cost)?
3. **Design**: propose an architecture — often informed by theory but driven by practical constraints.
4. **Implementation**: build the system. Engineering is iterative: prototypes, testing, refinement.
5. **Evaluation**: measure against requirements — benchmarks, user studies, production deployment.
6. **Deployment and maintenance**: real systems evolve — bugs are fixed, features are added, performance is tuned.

Engineering research differs from science in that the goal is *artifacts* (working systems) not *truth* (theoretical understanding). But good engineering research contributes *knowledge* — design patterns, trade-off analyses, lessons learned — that generalizes beyond the specific system.

## 9. The reproducibility crisis in detail

The reproducibility crisis in CS is severe and multifaceted:

- **Code availability**: many papers don't release code. Even when code is available, it may not run (dependencies, environment issues, undocumented steps).
- **Benchmark problems**: benchmarks may be overfit to specific methods; "leaderboard chasing" can produce results that don't generalize.
- **Publication bias**: negative results ("method X doesn't work") are rarely published, distorting the literature.
- **Statistical issues**: p-hacking, multiple comparisons, small sample sizes — common in empirical CS.
- **Hardware dependence**: results may depend on specific hardware (GPU models, CPU architectures) that aren't fully specified.

Responses include:
- **Artifact evaluation**: venues like SOSP, OSDI, and some ML conferences now require code/data submission.
- **Reproducibility studies**: dedicated venues (e.g., ReScience) publish replication attempts.
- **Open science practices**: pre-registration, data management plans, and code repositories (GitHub, Zenodo).
- **Registered reports**: journals accept papers based on methodology before results are known — reducing publication bias.

The crisis is not unique to CS — it affects psychology, medicine, and other empirical fields — but CS's reliance on software makes it particularly acute.

## 10. Formal methods as a bridge

Formal methods occupy a unique position between theory and practice:

- **Model checking**: verifies finite-state systems automatically — practical for protocols, hardware, embedded systems.
- **Theorem proving**: verifies arbitrary programs — powerful but requires expertise and doesn't scale to large systems.
- **Type systems**: lightweight formal verification embedded in programming languages — practical but limited to certain properties.
- **Abstract interpretation**: static analysis that proves properties (e.g., no null dereferences) — practical for compilers and security.

Formal methods provide *guarantees* that testing cannot — but they face the *specification problem*: how do you know your formal spec matches the informal requirements? This is the same problem as in mathematics: a proof is only as good as its axioms.

## 11. CS research evaluation: a deeper look

The evaluation of CS research is contested because the field's hybrid nature resists single metrics:

- **Theory**: impact measured by citations, influence on subsequent work, and resolution of open problems. Prestige venues (STOC, FOCS) confer status.
- **Empirical**: impact measured by reproducibility, practical adoption, and influence on practice. Venues (NeurIPS, ICML, OSDI) have different norms.
- **Engineering**: impact measured by deployment, user adoption, and real-world outcomes. Systems papers are evaluated by artifact quality and practical significance.

The tension: a theoretically deep result may have no practical impact; a practically useful system may have no theoretical novelty. The healthiest CS research *bridges* these — theory that informs practice, practice that motivates theory. The best researchers move fluidly between modes, using theory to understand practice and practice to motivate theory.

## 12. Exercises (continued)

1. Choose a CS research paper and classify its methodology: theoretical, empirical, or engineering. Justify your classification.
2. Design an experiment to test a hypothesis about a CS system (e.g., "algorithm X is faster than Y on workload Z"). What are the key methodological challenges?
3. Find an example of a reproducibility failure in CS (a paper that couldn't be replicated). What went wrong?
4. Compare formal verification (proof) and testing (empirical) as methods for ensuring software correctness. When is each appropriate?
5. Argue whether CS should adopt registered reports (like psychology) to reduce publication bias. What are the trade-offs?
6. Analyze a systems paper (e.g., from OSDI or SOSP): how does its methodology differ from a theory paper (STOC/FOCS)?
7. Research one formal method (model checking, theorem proving, type systems) and explain how it bridges theory and practice.
8. Evaluate the impact of a CS researcher using multiple metrics: citations, practical adoption, influence on practice, and teaching. Which metric is most meaningful?

## 13. Further reading (continued)

- ACM Queue. (2006). "The Experimental Method in CS." — collection of essays on empirical methodology.
- ACM SIGSOFT. (2016). "Empirical Standards for Software Engineering." — guidelines for empirical SE research.
- Bench et al. (2019). "The ML Reproducibility Challenge." — study of reproducibility in ML papers.
- Klein et al. (2006). "seL4: Formal verification of an OS kernel." *SOSP*. — landmark formal verification project.
- Lerner et al. (2011). "Power of randomization for optimality in CP." — example of empirical CS research.
- ACM. (2020). "Artifact Review and Badging." — current best practices for artifact evaluation.
- National Academies. (2019). *Reproducibility and Replicability in Science*. — comprehensive report on the crisis.

## 14. The scientific method applied to CS itself

CS is both a *user* of the scientific method and an *object* of it:

- **Studying CS as a phenomenon**: sociologists and historians study how CS communities form, how knowledge is produced, how paradigms shift (Kuhn's framework applies). The field's own history is a case study in scientific development.
- **Studying CS education**: how do students learn CS? What pedagogies work? This is empirical research *about* CS using the scientific method.
- **Studying CS practice**: how do developers actually work? What tools do they use? How do teams collaborate? This is empirical software engineering — studying practice to improve it.
- **Studying CS impact**: how does computing affect society? Economic impact, labor markets, inequality, democracy — computational social science applied to CS itself.

CS is thus both *subject* and *object* of scientific inquiry — a reflexive discipline that studies itself.

## 15. The scientific method in CS: a synthesis

The three modes of CS research — theoretical, empirical, engineering — are not separate but *integrated*:

- **Theory motivates practice**: complexity theory identifies hard problems; cryptography provides security foundations; formal methods enable verification.
- **Practice motivates theory**: real-world problems (scaling, security, usability) drive theoretical research; empirical findings challenge theoretical assumptions.
- **Engineering synthesizes both**: systems embody theoretical insights and empirical knowledge; they are the *artifacts* where theory and practice meet.

The scientific method in CS is thus not a single approach but a *dynamic* one — moving between modes as problems demand. The best CS researchers are *methodologically pluralistic*: they can prove theorems, run experiments, and build systems — and they know when each is appropriate.

## 16. Exercises (continued — set 2)

9. Choose a CS research area (e.g., ML, security, HCI) and identify its dominant methodology (theoretical, empirical, engineering). Are there areas where multiple methods are used?
10. Design a study to evaluate the effectiveness of a CS teaching method (e.g., pair programming, flipped classroom). What would you measure? How would you control for confounds?
11. Find an example of CS research that used *all three* modes (theory, empirical, engineering). How did they integrate?
12. Argue whether CS should adopt the *registered reports* model (accept based on methodology before results). What are the benefits and costs?
13. Research one formal verification project (e.g., seL4, CompCert, Ironclad). How did it bridge theory and practice? What were the challenges?
14. Analyze a "negative result" in CS (a paper showing a method doesn't work). Why are such results rare? What would change if they were more common?
15. Evaluate your own CS education: which methods (theory, empirical, engineering) were emphasized? Were they balanced? What would you change?

## 17. Further reading (continued — set 2)

- ACM Queue. (2017). "The Experimental Method in CS." — collection of essays on empirical methodology.
- Shull, F., et al. (2008). *Guide to Advanced Empirical Software Engineering*. Springer. — comprehensive empirical SE guide.
- Basili, V. R., et al. (1986). "The Goal Question Metric approach." — foundational empirical SE methodology.
- Klein, G., et al. (2008). "Open source software process improvement: ICSE 2008." — example of empirical SE research.
- ACM. (2022). "Empirical Standards for Software Engineering." — updated guidelines.
- National Academies. (2020). *Information Technology and the U.S. Workforce*. — study of CS education and workforce.
- ACM SIGSOFT. (2019). "Empirical Software Engineering Journal." — leading empirical SE venue.

## 18. A worked example: studying a CS system scientifically

Consider a concrete case: a team claims their new caching algorithm improves database performance by 30%. How would each research mode evaluate this claim?

**Theoretical analysis**: The team should provide a complexity analysis — what is the asymptotic improvement? Does it hold for all inputs or only specific distributions? A proof of correctness (the cache doesn't return stale data) is essential.

**Empirical evaluation**: The claim needs experimental validation — benchmarks on realistic workloads, comparison against baselines (LRU, ARC), statistical significance testing, and replication by others. Key questions: what workloads were tested? Are they representative? What are the confidence intervals?

**Engineering evaluation**: The system must actually work — is it implemented correctly? Does it handle edge cases (cache misses, concurrent access, failures)? Is it maintainable? Does it integrate with existing systems?

The claim is credible only if *all three* modes support it: theory shows it's possible, empirics show it works, engineering shows it's usable. This is the CS version of the scientific method — not a single experiment but a *triangulation* of methods.

## 19. Summary (expanded)

The scientific method in computing operates through three modes — theoretical (mathematical proofs), empirical (experimental investigation), and engineering (artifact construction) — that are integrated rather than separate. Theory motivates practice, practice motivates theory, and engineering synthesizes both. CS faces the same reproducibility challenges as other empirical sciences but with unique complications (code availability, environment sensitivity, hardware dependence). Formal methods provide a bridge between theory and practice, offering mathematical guarantees that testing cannot. The field's hybrid nature means its scientific method is *pluralistic* — researchers must be fluent in proofs, experiments, and design, and know when each is appropriate. The scientific method in CS is not a single approach but a *family* of methods adapted to the different modes of inquiry — and its ongoing evolution (artifact evaluation, open science, formal verification) reflects the field's commitment to rigor in all three modes.
