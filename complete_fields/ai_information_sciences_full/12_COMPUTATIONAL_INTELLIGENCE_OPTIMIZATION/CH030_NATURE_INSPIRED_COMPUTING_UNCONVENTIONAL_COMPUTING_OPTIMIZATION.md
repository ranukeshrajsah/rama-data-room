---
domain_id: AIIS-12-030
title: Nature-Inspired Computing, Unconventional Computing, and Optimization Methods
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div12-15
keywords: [artificial immune systems, cellular automata, memetic algorithms, reservoir computing, neuromorphic computing, linear programming, nonlinear programming, integer programming, combinatorial optimization, Bayesian optimization, metaheuristics, hyperparameter optimization, AutoML]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/12_COMPUTATIONAL_INTELLIGENCE_OPTIMIZATION/CH030_NATURE_INSPIRED_COMPUTING_UNCONVENTIONAL_COMPUTING_OPTIMIZATION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Nature-Inspired Computing, Unconventional Computing, and Optimization Methods

## Abstract

This chapter completes the computational-intelligence and optimization landscape. It covers the less-centralized branches of nature-inspired computing — artificial immune systems, cellular automata, memetic algorithms, artificial life, and bio-inspired hardware such as reservoir and neuromorphic computing — and then surveys the classical and modern optimization toolkit: linear, nonlinear, and integer programming; combinatorial optimization; metaheuristic taxonomy; Bayesian optimization; hyperparameter optimization; and automated machine learning (AutoML). The organizing argument is that "optimization" in modern AI spans a spectrum from exact polynomial-time methods (linear programming via interior-point methods), through NP-hard but practically solved classes (mixed-integer programming), to derivative-free stochastic methods for black-box objectives (Bayesian optimization, CMA-ES, evolutionary algorithms). Each section gives the mathematical formulation, representative algorithms, complexity status, and honest assessment of where the method excels versus where it is displaced by learning-based alternatives. The chapter closes with the observation that the field is converging: Bayesian optimization is now standard for hyperparameter and architecture search, gradient-based methods dominate smooth large-scale problems, and nature-inspired metaphors persist mainly where interpretability, hardware constraints, or problem structure favors them.

## Keywords

artificial immune systems, cellular automata, memetic algorithms, reservoir computing, neuromorphic computing, linear programming, nonlinear programming, integer programming, combinatorial optimization, Bayesian optimization, hyperparameter optimization, AutoML, metaheuristics

## 1. Nature-Inspired Computing Beyond Swarms and Evolution

Chapter 29 covered the three canonical pillars of computational intelligence. Several other nature-inspired paradigms deserve treatment because they solve structurally different problems.

### 1.1 Artificial immune systems

Artificial immune systems (AIS) borrow from immunology: the immune system distinguishes self from non-self, remembers prior infections, and mounts layered responses. The dominant model is the **negative selection algorithm** (Forrest et al., 1994): generate detectors that fail to match "self" patterns; any detector matching non-self raises an alarm. Used historically for anomaly detection and intrusion detection [HISTORICAL — effective on low-dimensional data; largely displaced by statistical and ML anomaly detectors on high-dimensional data]. The **clonal selection algorithm** evolves candidate solutions by simulating affinity maturation: high-affinity (low-error) solutions are cloned and mutated at rates inversely proportional to affinity, concentrating search effort on promising regions. The **danger theory** and **artificial immune networks** extend this to multi-agent pattern recognition. AIS remains a niche but instructive example of how a biological metaphor can produce a working anomaly-detection method [ESTABLISHED as a technique; EMERGING as to whether immunological metaphors add value over standard methods].

### 1.2 Cellular automata and artificial life

Cellular automata (CA) are discrete dynamical systems: a grid of cells, each in a finite state, updated synchronously by a local rule. Conway's Game of Life (1970) demonstrated that simple local rules produce complex emergent behavior — gliders, oscillators, and Turing-complete computation. Wolfram's classification (Classes I–IV, 1983–84) organized CA by long-term behavior: homogeneous, periodic, chaotic, and "complex" — the class supporting universal computation [ESTABLISHED]. CAs are used in traffic modeling, fluid simulation, cryptography, and as testbeds for emergence; their relevance to AI is primarily as a substrate for studying emergence and distributed computation [ESTABLISHED].

Artificial life (ALife) generalizes this: systems of interacting agents exhibiting lifelike properties — self-replication, metabolism, evolution. ALife research overlaps with swarm robotics, evolutionary computation, and complexity science; it contributes more to understanding emergence than to practical optimization [ESTABLISHED].

### 1.4 Other metaphor-driven metaheuristics

The swarm literature spawned a large family of metaphor-driven algorithms: the firefly algorithm (attraction inversely proportional to distance squared), bat algorithm (frequency-tuned echolocation pulses), cuckoo search (Levy flights for brood parasitism), grey wolf optimizer, whale optimization, and many more [EMERGING]. These share a common structure — population of agents, attraction/repulsion or Levy-flight movement, fitness-based selection — and a common criticism: their biological metaphors are loose, and rigorous comparisons often show them no better than well-tuned PSO or DE [CONTESTED]. The No Free Lunch theorem (Chapter 29, Section 8) predicts exactly this: no algorithm dominates across all problems; reported superiority usually reflects benchmark selection [ESTABLISHED].

### 1.5 Memetic algorithms

Memetic algorithms (Moscato, 1989) hybridize evolutionary search with local search: each offspring is improved by a local optimizer (hill-climbing, tabu, or problem-specific heuristics) before selection. The name invokes memes — units of cultural transmission — paralleling genes. Memetic algorithms dominate on problems where local structure is exploitable (e.g., TSP variants, scheduling) because they combine GA's global exploration with local search's rapid convergence [ESTABLISHED]. The tradeoff is cost: local optimization per offspring is expensive, so population sizes must be small. Modern "memetic" hybrids are ubiquitous in practice even when not labeled as such — Lamarckian evolution in NEAT, memetic NAS, and local-search-enhanced genetic programming all instantiate the pattern [ESTABLISHED].

## 2. Unconventional Computing Paradigms

### 2.1 Reservoir computing

Reservoir computing (Jaeger, 2001; Maass et al., 2002) addresses a specific problem: training recurrent neural networks is hard because gradients must propagate through time. RC sidesteps this by fixing a large, randomly connected recurrent "reservoir" and training only a linear readout layer:

$$\mathbf{h}(t+1) = \tanh(\mathbf{W}_{in}\mathbf{u}(t) + \mathbf{W}_{rec}\mathbf{h}(t) + \mathbf{b})$$
$$\hat{y}(t) = \mathbf{W}_{out}\mathbf{h}(t)$$

where $\mathbf{W}_{rec}$ is a sparse random matrix scaled to the edge of chaos (spectral radius $\rho(\mathbf{W}_{rec}) \approx 0.9$–$1.0$). Only $\mathbf{W}_{out}$ is trained, typically by ridge regression — making RC training orders of magnitude faster than backpropagation-through-time for temporal tasks [ESTABLISHED]. Echo state networks (ESN, Jaeger) and liquid state machines (LSM, Maass) are the two canonical instantiations. RC is used in time-series prediction, speech processing, and robotics; its limitation is that the fixed reservoir cannot be adapted to the task, capping achievable accuracy below fully trained RNNs on complex tasks [ESTABLISHED].

### 2.2 Neuromorphic computing

Neuromorphic computing implements neural-network-like computation in specialized hardware that mimics biological neural organization: event-driven spiking neurons, colocated memory and computation (no von Neumann bottleneck), and massively parallel analog or mixed-signal circuits. Representative systems include IBM's TrueNorth and NorthPole, Intel's Loihi/Loihi 2, and SpiNNaker (Manchester) [ESTABLISHED]. Spiking neurons communicate via discrete spikes rather than continuous activations; learning uses spike-timing-dependent plasticity (STDP) or surrogate-gradient methods. The promise is orders-of-magnitude energy efficiency for inference on edge devices; the challenge is that programming and training spiking networks remains immature — accuracy on standard benchmarks lags conventional deep learning by a significant margin [EMERGING]. Neuromorphic hardware is best viewed as a research bet on the physical substrate of intelligence rather than a deployed technology [CONTESTED as to near-term practical impact].

### 2.3 Other unconventional substrates

- **Quantum computing for optimization**: quantum annealing (D-Wave) and variational quantum algorithms target combinatorial optimization; current hardware is limited to small problem sizes and noisy operation — practical advantage unproven [EMERGING, contested].
- **Physical reservoir computing**: using physical systems (optical, mechanical, memristive) as reservoirs exploits their natural dynamics — fast and energy-efficient but difficult to program precisely [EMERGING].
- **DNA computing and molecular computation**: theoretical and experimental demonstrations of computation via DNA hybridization (Adleman, 1994); far from practical for general-purpose AI but relevant to molecular information processing [HISTORICAL/EMERGING].
- **In-memory and analog computing**: storing weights in memristor crossbars and computing via Ohm's law eliminates the von Neumann bottleneck for matrix operations; IBM's analog AI chips demonstrate this for inference, though precision and noise remain challenges [EMERGING].
- **Oscillator and Ising machines**: networks of coupled oscillators or Ising spins solve combinatorial optimization via physical dynamics — coherent Ising machines and laser-based systems show promise for specific problem classes but remain research prototypes [EMERGING].

## 3. Optimization: Foundations and Taxonomy

### 3.1 The optimization problem

An optimization problem seeks $x^* = \arg\min_{x \in \mathcal{X}} f(x)$ subject to constraints $g_i(x) \le 0$, $h_j(x) = 0$, and $x \in \mathcal{X} \subseteq \mathbb{R}^n$ (or discrete spaces). Complexity classes organize solvability [ESTABLISHED]:

- **P**: solvable in polynomial time — linear programming, shortest paths, matching.
- **NP-hard**: no known polynomial algorithm — integer programming, TSP, SAT.
- **NP-complete**: NP-hard and in NP — SAT, 3-SAT, Hamiltonian cycle.
- **#P, PSPACE**: counting and quantified problems — #SAT, QBF.

### 3.2 Linear programming

Linear programming (LP) minimizes a linear objective over a polytope:

$$\min \mathbf{c}^\top \mathbf{x} \quad \text{s.t.} \quad A\mathbf{x} \le \mathbf{b},\ \mathbf{x} \ge 0$$

The simplex method (Dantzig, 1947) walks vertices; interior-point methods (Khachiyan's ellipsoid, Karmarkar's projective, and modern path-following) traverse the interior and are polynomial-time ($O(n^{3.5}L)$-ish bounds, much better in practice). Modern solvers (Gurobi, CPLEX, HiGHS, open-source) solve LPs with millions of variables in seconds [ESTABLISHED]. LP is the workhorse of operations research, supply chains, scheduling relaxations, and — crucially — the relaxation used inside mixed-integer solvers [ESTABLISHED].

### 3.3 Nonlinear programming

NLP extends LP to nonlinear objectives and constraints. Convex NLP (convex objective, convex feasible set) is tractable: any local minimum is global, and interior-point/SQP methods converge reliably [ESTABLISHED]. Non-convex NLP is NP-hard in general; practical methods include sequential quadratic programming (SQP), interior-point for NLP, augmented Lagrangian methods, and — for smooth problems — gradient-based methods (covered in Chapter 7's optimization math). NLP underlies neural network training (non-convex but empirically tractable), optimal control, and engineering design [ESTABLISHED].

### 3.4 Integer and mixed-integer programming

Integer programming requires some or all variables to take integer values:

$$\min \mathbf{c}^\top \mathbf{x} \quad \text{s.t.} \quad A\mathbf{x} \le \mathbf{b},\ \mathbf{x} \ge 0,\ x_i \in \mathbb{Z} \text{ for } i \in I$$

MIP solvers (Gurobi, CPLEX, SCIP, HiGHS) combine branch-and-bound (partition the feasible region, solve LP relaxations at nodes) with cutting planes (valid inequalities that tighten relaxations) and presolve reductions. Despite NP-hardness, modern MIP solvers solve industrial instances with millions of variables — airline scheduling, supply-chain optimization, portfolio construction — that were intractable a decade ago [ESTABLISHED]. The practical lesson: worst-case complexity does not predict real-world performance; problem structure matters enormously. MIP is now used inside ML pipelines for feature selection, neural architecture constraints, and interpretable model fitting (e.g., optimal sparse decision trees) [EMERGING].

### 3.5 Combinatorial optimization

Combinatorial problems optimize over discrete structures — permutations, subsets, graphs. Canonical NP-hard problems: traveling salesman (TSP), knapsack, graph coloring, maximum satisfiability (MaxSAT), set cover. Algorithmic strategies:

- **Exact**: branch-and-bound, dynamic programming (pseudo-polynomial for knapsack), inclusion-exclusion, meet-in-the-middle. Feasible for moderate sizes or special structure (planar graphs, bounded treewidth) [ESTABLISHED].
- **Approximation**: polynomial-time algorithms with provable worst-case ratios — e.g., Christofides' 1.5-approximation for metric TSP, greedy ln(n)-approximation for set cover, PTAS for Euclidean TSP [ESTABLISHED].
- **Heuristic/metaheuristic**: local search, simulated annealing, tabu search, genetic algorithms, large neighborhood search. No guarantees but often excellent in practice [ESTABLISHED].

The distinction between approximation algorithms (guaranteed ratio) and heuristics (no guarantee) is fundamental and often blurred in applied literature [ESTABLISHED].

### 3.6 Constraint programming

Constraint programming (CP) solves problems by declaring constraints on variables and letting a solver propagate them — a complementary paradigm to optimization. CP solvers (Gecode, OR-Tools, Choco) excel at scheduling, routing, and configuration problems where constraints are complex but the objective is secondary [ESTABLISHED]. Modern solvers integrate CP with MIP (CP-SAT in OR-Tools combines SAT solving with linear relaxation) — the boundary between "optimization" and "constraint satisfaction" is increasingly blurred in practice [ESTABLISHED].

## 4. Metaheuristics and Derivative-Free Optimization

### 4.1 Taxonomy

Metaheuristics are general-purpose search procedures that explore a solution space without problem-specific structure [ESTABLISHED]:

- **Trajectory methods**: simulated annealing, tabu search, iterated local search — single-solution methods with acceptance criteria.
- **Population methods**: genetic algorithms, evolution strategies, particle swarm, differential evolution, memetic algorithms — maintain and evolve solution populations (Chapter 29).
- **Hybrid**: memetic algorithms, hyper-heuristics (which select among heuristics), matheuristics (metaheuristics embedding exact solvers).

### 4.2 Simulated annealing and tabu search

Simulated annealing (Kirkpatrick et al., 1983) accepts worsening moves with probability $\exp(-\Delta f / T)$, cooling $T$ over time — inspired by metallurgical annealing. It converges to global optima under slow cooling schedules for certain problem classes, but practical schedules are heuristic [ESTABLISHED]. Tabu search maintains a short-term memory of recently visited solutions (tabu list) to prevent cycling and force diversification; it is highly effective on scheduling and routing [ESTABLISHED]. Both remain competitive on combinatorial problems where MIP is too slow and construction heuristics too weak [ESTABLISHED].

### 4.3 Bayesian optimization

Bayesian optimization (BO) is the dominant modern method for expensive black-box optimization — the standard engine for hyperparameter tuning and neural architecture search [ESTABLISHED]. The idea: place a probabilistic surrogate model (typically Gaussian process regression) over the objective, then iteratively select the next evaluation point by maximizing an acquisition function that trades off exploration and exploitation:

$$\alpha(x) = \mu(x) + \beta\,\sigma(x) \quad \text{(UCB)}$$
$$\alpha(x) = \mathbb{E}[\max(f^* - f(x), 0)] \quad \text{(EI)}$$

where $\mu, \sigma$ are the GP posterior mean and variance. GP regression provides calibrated uncertainty estimates that acquisition functions exploit; the cost is $O(n^3)$ per iteration in the number of observations $n$, limiting BO to $\lesssim 1000$ evaluations without approximation [ESTABLISHED]. Variants include TPE (tree-structured Parzen estimators, used in Optuna), random-forest surrogates, and multi-fidelity BO for cheap low-fidelity evaluations [ESTABLISHED].

### 4.4 Hyperparameter optimization and AutoML

Hyperparameter optimization (HPO) is the application of optimization to ML's own meta-parameters: learning rates, regularization strengths, architecture choices, batch sizes. Methods range from grid/random search (baselines) through BO to multi-fidelity methods (successive halving, Hyperband) and weight-sharing methods (NAS via ENAS/DARTS) [ESTABLISHED]. **AutoML** generalizes HPO to the full pipeline: feature engineering, model selection, preprocessing, and ensembling — commercial systems (Google AutoML, H2O Driverless AI, Auto-sklearn) automate much of what data scientists did manually [ESTABLISHED]. The 2019–present explosion of foundation models has shifted AutoML's center of gravity from tabular ML to LLM configuration: prompt optimization, retrieval pipeline tuning, and agent design are the new "hyperparameters" [EMERGING].

### 4.5 Multi-fidelity and warm-start methods

Real-world optimization rarely offers a single expensive objective. **Multi-fidelity optimization** exploits cheap approximations — low-resolution simulations, few training epochs, subsampled data — to screen candidates before expensive full-fidelity evaluation. Successive halving (Jamieson & Talwalkar, 2016) allocates resources to promising candidates in successive rounds; Hyperband (Li et al., 2017) formalizes this as a bandit problem with theoretical guarantees [ESTABLISHED]. **Warm-starting** transfers knowledge from related problems — a solution to one scheduling instance seeds the search for a similar instance — exploiting problem similarity to reduce search effort [ESTABLISHED]. Both techniques are now standard in HPO and scientific computing where evaluations cost hours or days [ESTABLISHED].

## 5. Comparative Analysis

| Method class | Problem type | Optimality guarantee | Cost | Best for |
|---|---|---|---|---|
| LP | Continuous linear | Exact (polynomial) | Fast | Relaxations, scheduling, network flow |
| Convex NLP | Smooth convex | Exact (local=global) | Fast–medium | Engineering design, control |
| MIP | Mixed integer/continuous | Exact (worst-case exponential) | Medium–slow | Scheduling, routing, selection |
| Combinatorial exact | Discrete structured | Exact or approximation | Exponential worst-case | Small/structured instances |
| Metaheuristics | Any | None (heuristic) | Variable | Large/discrete/black-box |
| Bayesian optimization | Expensive black-box | Probabilistic (no guarantee) | $O(n^3)$/iter | HPO, NAS, simulation tuning |
| Gradient methods | Smooth differentiable | Local (often global in practice) | Fast | NN training, large-scale ML |

[ESTABLISHED] for the qualitative structure; specific solver performance evolves rapidly.

## 6. Applications

- **Operations research**: supply chains, logistics, scheduling, energy markets, portfolio optimization — MIP and LP remain dominant [ESTABLISHED].
- **Machine learning**: hyperparameter tuning (BO), architecture search (NAS), feature selection (MIP/GA), ensemble construction [ESTABLISHED].
- **Scientific computing**: simulation calibration, experimental design, inverse problems, materials discovery (Bayesian optimization is standard for expensive experiments) [ESTABLISHED].
- **Engineering**: structural optimization, control design, robust design under uncertainty [ESTABLISHED].
- **Emerging**: AutoML for LLM pipelines, multi-fidelity BO for training neural networks, MIP-based interpretability [EMERGING].

### 6.1 Optimization in scientific discovery

Optimization is not merely an engineering tool — it is a scientific instrument. Bayesian optimization drives **self-driving laboratories**: robotic systems that autonomously design, execute, and learn from experiments to discover new materials, catalysts, and drugs [EMERGING — active research frontier]. In each cycle, the system proposes experiments (via acquisition functions), executes them (via robotics), updates its surrogate model, and repeats — closing the loop between hypothesis and experiment [EMERGING]. This represents optimization's deepest integration with AI: the optimizer is not solving a fixed problem but actively constructing the problem space through experimentation [EMERGING].

## 7. Limitations and Open Problems

- **No free lunch**: Wolpert & Macready's no-free-lunch theorems prove that averaged over all problems, no optimization algorithm outperforms any other — performance is always problem-structure-dependent [ESTABLISHED, mathematically proven].
- **Scalability of exact methods**: MIP and combinatorial methods degrade exponentially; hybrid methods (LNS, matheuristics) mitigate but do not eliminate this [ESTABLISHED].
- **Black-box optimization limits**: BO's cubic scaling and curse of dimensionality limit it to $\lesssim 100$ effective dimensions; high-dimensional BO is an active research area [EMERGING].
- **AutoML brittleness**: automated pipelines can overfit validation sets, fail silently on distribution shift, and produce systems no human understands — governance concerns [EMERGING].
- **Neuromorphic/reservoir maturity**: both paradigms show promise but lack the software ecosystems and proven accuracy of conventional deep learning [EMERGING].

## 8. Conclusion / Synthesis

The optimization landscape spans a spectrum from provably polynomial methods (LP, convex NLP) through practically tractable NP-hard methods (MIP, combinatorial with structure) to heuristic and learning-based methods for problems lacking structure or gradients. Nature-inspired computing — immune systems, cellular automata, memetic algorithms — occupies the heuristic end, contributing useful metaphors and occasionally useful algorithms. Unconventional computing — reservoir and neuromorphic — attacks the hardware and training-efficiency problem rather than the optimization problem directly. The unifying theme across all of Chapter 29 and this chapter is that optimization is the common substrate: every intelligent system, whether a fuzzy controller, a trained neural network, or an AutoML pipeline, ultimately solves an optimization problem — and the choice of algorithm is dictated less by the objective than by the structure, cost, and differentiability of the landscape.

## Cross-References

- Chapter 29 (Evolutionary Computation, Swarm Intelligence, and Fuzzy Systems; AIIS-12-029) — the population-based and metaphor-driven half of this two-chapter treatment.
- Chapter 7 (Calculus and Optimization Mathematics; division 02) — formal optimization theory, convexity, and gradient methods underlying NLP and NN training.
- Chapter 10 (Discrete Mathematics, Logic, Algorithms, Complexity; division 02) — NP-completeness, approximation theory, and algorithmic complexity foundations.
- Chapter 4 (Machine Learning; AIIS-04-016) — ML as empirical risk minimization; HPO and AutoML automate the ML pipeline itself.
- Chapter 22 (ML Engineering and Lifecycle; AIIS-04-022) — where AutoML and MLOps meet deployed ML systems.
- Chapter 9 (Knowledge Representation and Reasoning; division 09) — combinatorial optimization appears in planning, scheduling, and CSP solving.
- Chapter 30 internal — Chapter 11 (Problem Solving and Search; AIIS-03-011) covers classical search algorithms that complement metaheuristics.
- Chapter 14 (Planning and Scheduling; AIIS-03-014) — scheduling is a canonical MIP/CP application.
- Chapter 47 (Ontologies and the Semantic Web; AIIS-09-047) — ontology alignment and entity resolution are combinatorial problems at scale.

## References / Further Reading

- Dantzig, G. B. (1963). *Linear Programming and Extensions*. Princeton University Press.
- Nemhauser, G. L., & Wolsey, L. A. (1988). *Integer and Combinatorial Optimization*. Wiley.
- Wolsey, L. A., & Nemhauser, G. L. (1999). *Integer and Combinatorial Optimization* (revised). Wiley.
- Kirkpatrick, S., Gelatt, C. D., & Vecchi, M. P. (1983). Optimization by simulated annealing. *Science*, 220(4598), 671–680.
- Glover, F., & Laguna, M. (1997). *Tabu Search*. Kluwer.
- Jones, D. R., Schonlau, M., & Welch, W. J. (1998). Efficient global optimization of expensive black-box functions. *Journal of Global Optimization*, 13, 455–492.
- Snoek, J., Larochelle, H., & Adams, R. P. (2012). Practical Bayesian optimization of machine learning algorithms. *NeurIPS*.
- Akiba, T., Sano, S., Yanase, T., Ohta, T., & Koyama, M. (2019). Optuna: A next-generation hyperparameter optimization framework. *KDD*.
- Thornton, C., et al. (2013). Auto-WEKA: Combined selection and hyperparameter optimization of classification algorithms. *KDD*.
- Feurer, M., et al. (2015). Efficient and robust automated machine learning. *NeurIPS*.
- Wolpert, D. H., & Macready, W. G. (1997). No free lunch theorems for optimization. *IEEE Transactions on Evolutionary Computation*, 1(1), 67–82.
- Forrest, S., Perelson, A. S., Allen, L., & Cherukuri, R. (1994). Self-nonself discrimination in a computer. *IEEE Symposium on Research in Security and Privacy*.
- Jaeger, H. (2001). The "echo state" approach to analysing and training recurrent neural networks. *GMD Report 148*.
- Maass, W., Natschläger, T., & Markram, H. (2002). Real-time computing without stable states. *Neural Computation*, 14(11), 2531–2560.
- Moscato, P. (1989). On evolution, search, optimization, genetic algorithms and martial arts. *Caltech Concurrent Computation Program Report*.
- Akopyan, F., et al. (2015). TrueNorth: Design and tool flow of a 65 mW 1 million neuron programmable neurosynaptic chip. *IEEE Transactions on CAD*.
- Davies, M., et al. (2018). Loihi: A neuromorphic manycore processor with on-chip learning. *IEEE Micro*, 38(1), 82–99.
- Wolfram, S. (1984). Universality and complexity in cellular automata. *Physica D*, 10(1–2), 1–35.
