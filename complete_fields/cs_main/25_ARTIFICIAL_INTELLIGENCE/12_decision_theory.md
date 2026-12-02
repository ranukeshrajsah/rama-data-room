---
id: decision-theory-ai
title: "Decision Theory, Utility, and Sequential Decision Making"
domain: artificial_intelligence
subdomain: reasoning
abstract: "A treatise on decision theory as the mathematical foundation for rational choice under uncertainty: expected utility, decision trees, multi-attribute utility, value of information, and the bridge to Markov decision processes and reinforcement learning."
keywords: ["decision theory", "expected utility", "utility theory", "decision trees", "MDP", "value of information"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "von Neumann, J. & Morgenstern, O. (1944). Theory of Games and Economic Behavior. Princeton University Press."
  - "Raiffa, H. (1968). Decision Analysis: Introductory Lectures on Choices under Uncertainty. Addison-Wesley."
  - "Puterman, M. L. (1994). Markov Decision Processes: Discrete Stochastic Dynamic Programming. Wiley."
evidence_class: mathematically_proven
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/25_ARTIFICIAL_INTELLIGENCE/12_decision_theory.md
document_type: document
last_reviewed: 2026-11-25
---

# Decision Theory, Utility, and Sequential Decision Making

## Rational choice under uncertainty

**Decision theory** formalizes how an agent should choose among alternatives when outcomes are uncertain. The von Neumann–Morgenstern (1944/1947) framework axiomatizes rational preference: completeness, transitivity, continuity, and independence. A key result is the **representation theorem**: any preference relation satisfying these axioms can be represented by an expected utility function `U(a) = Σ_s P(s|a)·u(s)` over outcomes.

The **expected utility (EU)** hypothesis says a rational agent chooses the action maximizing expected utility. EU has known paradoxes — the **Allais paradox** (certainty effect), **Ellsberg paradox** (ambiguity aversion), and **St. Petersburg paradox** (infinite expected value) — which motivated alternatives: prospect theory (Kahneman & Tversky, 1979) with loss aversion and probability weighting, rank-dependent utility, and maxmin EU for ambiguity. In AI applications, EU remains the dominant formalism because it composes cleanly with probabilistic inference.

## Decision analysis tools

- **Decision trees**: represent sequential choices and chance events as a tree; evaluate by rolling back expected values. Used in medical decision analysis, engineering design.
- **Influence diagrams**: compact DAG representation combining probabilistic inference with decision nodes and utility nodes — the graphical bridge to MDPs.
- **Multi-attribute utility theory (MAUT)**: decompose utility over attributes (cost, safety, time) using additive or multiplicative forms; requires preferential independence assumptions.
- **Value of information (VOI)**: the expected gain in utility from observing a variable before deciding. VOI = expected value with free information − value without. Guides experiment design (which sensor to add, which test to run) — connects to active learning and Bayesian experimental design.
- **Sensitivity analysis**: how robust is the optimal decision to probability/utility perturbations; tornado diagrams, threshold analysis.

## From single decisions to sequential decisions

Single-shot EU extends to **sequential decision making** via **Markov decision processes (MDPs)**: states `S`, actions `A`, transition probabilities `P(s'|s,a)`, reward `r(s,a)`, discount `γ`. The goal is a policy `π(s)` maximizing expected discounted return:

```
V^π(s) = E[ Σ_{t=0}^∞ γ^t r(s_t, a_t) ]
```

Bellman optimality: `V*(s) = max_a Σ_{s'} P(s'|s,a) [r(s,a) + γ V*(s')]`. Exact solution methods: value iteration and policy iteration — polynomial in state space but exponential in practice for large problems. This is the formal foundation of reinforcement learning (see companion ML treatise).

**Partially observable MDPs (POMDPs)** extend MDPs with observation models; optimal policies condition on belief states (posterior distributions over states). POMDPs are PSPACE-hard in general; approximate solvers (point-based methods like SARSOP, POMCP) scale to moderate problems. POMDPs formalize active perception and sensor planning.

## Game-theoretic extensions

When multiple agents decide simultaneously, decision theory becomes **game theory**:

- **Normal-form games**: payoff matrices; Nash equilibrium as solution concept.
- **Extensive-form games**: sequential moves with imperfect information; solved by backward induction or equilibrium refinements.
- **Mechanism design**: reverse game theory — design the game so strategic behavior produces desired outcomes (auctions, voting, markets).
- **Team decision theory**: cooperative agents sharing a utility function but possibly different information — decentralized POMDPs (Dec-POMDPs), NEXP-hard in general.

## AI applications

- **Medical decision support**: treatment selection via decision trees/MDPs.
- **Autonomous systems**: POMDP planning for navigation under uncertainty.
- **Recommender systems**: utility models of user preferences (multi-armed bandits for exploration).
- **Resource allocation**: scheduling, portfolio selection, market design.
- **AI safety**: specification of reward functions is a utility elicitation problem; inverse reinforcement learning (Ng & Russell 2000) infers utilities from observed behavior.
- **Human-AI interaction**: aligning system utility functions with human values is the core of AI alignment (see Generative AI alignment treatise).

## Reference-class problems

- **Elicitation**: how to extract a utility function from a human is itself a research problem — people are poor at specifying utilities directly; methods include standard gambles, pairwise comparisons, and ML-assisted preference learning.
- **Non-expected utility**: prospect theory and related models better describe human choice but complicate AI system design.
- **Scalable computation**: exact EU maximization is #P-hard in general; approximation methods (sampling, variational) trade guarantees for feasibility.

## References within the treatise

von Neumann & Morgenstern (1944); Raiffa (1968); Kahneman & Tversky (1979); Puterman (1994); Ng & Russell (2000) inverse RL; Boutilier et al. (1999) on structured utility functions.

## The von Neumann–Morgenstern axioms in detail

The representation theorem rests on four axioms over lotteries (probability distributions over outcomes). Understanding them is essential because every non-EU model relaxes one:

- **Completeness**: for any two lotteries `L1, L2`, either `L1 ≽ L2`, `L2 ≽ L1`, or both (indifference). Rational agents can always compare options.
- **Transitivity**: `L1 ≽ L2` and `L2 ≽ L3` implies `L1 ≽ L3`. Eliminates preference cycles (Condorcet-style intransitivity makes "optimal" undefined).
- **Continuity** (Archimedean property): if `L1 ≻ L2 ≻ L3`, there exists `p ∈ (0,1)` with `L2 ~ p·L1 + (1−p)·L3`. This guarantees a utility scale exists with no infinite gaps — the technical axiom enabling the expected-utility integral.
- **Independence** (sure-thing principle): if `L1 ~ L2`, then `p·L1 + (1−p)·M ~ p·L2 + (1−p)·M` for any lottery `M`. Common consequence shared with any third option shouldn't reverse a preference. This is the axiom Allais-style experiments violate: people treat the *certainty* component differently when it is mixed with a common consequence.

**Representation theorem**: preferences satisfying all four axioms admit a utility function `u` (unique up to positive affine transformation) and the preference `L1 ≽ L2` iff `E[u(L1)] ≥ E[u(L2)]`. The proof constructs `u` by fixing three reference outcomes `x ≻ y ≻ z` and defining `u(x')` as the probability `p` such that `x' ~ p·x + (1−p)·z` — standard gambles calibrate the scale.

## Worked example: EU maximization

A medical decision: treat or not treat. Test result `T+` has sensitivity 0.9, specificity 0.85; disease prevalence 0.01. Treatment costs utility 0.02 (side effects) but cures disease: untreated disease costs utility 0.5. Treat utility if disease: 0.95 (mostly cured); treat if healthy: 0.98 (just side-effect cost).

Compute posteriors: `P(D|T+) = 0.9·0.01 / (0.9·0.01 + 0.15·0.99) = 0.009/0.1575 ≈ 0.057`.

- Treat after T+: `EU = 0.057·0.95 + 0.943·0.98 ≈ 0.978`
- Don't treat after T+: `EU = 0.057·0.5 + 0.943·1.0 ≈ 0.9715`

Treating wins by ~0.007 — a razor-thin margin. This illustrates decision analysis's real value: it quantifies *how close* the decision is, which drives the next question — the value of better information. A perfect test has VOI equal to the expected gain from always choosing correctly; the actual imperfect test has VOI ≈ `P(correct switch) × margin`, often much smaller than the test's cost. This is VOI in miniature and the foundation of Bayesian experimental design.

## Decision trees: rollback procedure

A decision tree alternates **decision nodes** (squares — agent chooses) and **chance nodes** (circles — nature chooses with known probabilities). Evaluation rolls back from leaves:

1. At each chance node, compute `EV = Σ p_i · value_i` over branches.
2. At each decision node, choose the branch with maximum EV (for maximization).
3. The tree's value is the EV at the root.

For sequential decisions with learning (test-then-treat), the tree becomes exponential in the number of tests — which is why influence diagrams (compact factorization) and POMDPs (belief-state compression) were invented. The rollback procedure is exact for trees but the tree *construction* is the modeling challenge: enumerating all contingencies is where analysts cut corners and bias enters.

## Multi-attribute utility theory (MAUT)

When outcomes have multiple attributes (cost, safety, time, environmental impact), MAUT decomposes utility. The simplest model is **additive utility**: `U(x) = Σ w_i · u_i(x_i)` — requires *preferential independence* (ranking on one attribute doesn't depend on others' levels) and *utility independence* (risk attitudes separable). When independence fails, use **multiplicative utility**: `U = (Π(1 + k·w_i·u_i) − 1)/k`, or keep the full joint utility table for small attribute counts. In practice, MAUT's main AI-era use is inside recommender systems and multi-objective RL, where learned reward models implicitly implement additive decompositions.

## MDPs: algorithms and pseudocode

The MDP tuple `⟨S, A, P, r, γ⟩` induces the Bellman equations. Two exact solution methods:

**Value iteration** (asynchronous or synchronous):
```
V_{k+1}(s) = max_a Σ_{s'} P(s'|s,a) [r(s,a,s') + γ V_k(s')]
```
Iterate until `||V_{k+1} − V_k||_∞ < ε`; policy extraction: `π(s) = argmax_a Q(s,a)` where `Q(s,a) = Σ P·[r + γV]`. Contraction factor `γ` gives geometric convergence: `O(log(1/ε)/(1−γ))` iterations — with `γ = 0.99` that's ~700 iterations per unit of initial error reduction, which is why large state spaces still hurt.

**Policy iteration**: alternate policy evaluation (solve linear system `V^π = r^π + γP^πV^π` — exact or iteratively) with policy improvement (`π'(s) = argmax_a Q^π(s,a)`); terminates in finite steps for finite MDPs and typically far fewer iterations than value iteration, but each iteration is costlier.

For large/infinite spaces: **approximate dynamic programming** (fitted value iteration — fit a function approximator to Bellman backups), **Monte Carlo methods** (every-visit MC, TD(λ) — sample trajectories instead of enumerating transitions), and **policy gradients** (REINFORCE, actor-critic — optimize `π_θ` directly). These are the algorithmic foundation of reinforcement learning; see the ML treatise for the full taxonomy.

## POMDPs: belief states formalized

A POMDP adds observation model `O(o|s',a)`; the agent cannot see `s` directly. The key insight: the **belief state** `b(s) = P(s_t = s | history)` is a sufficient statistic — the optimal policy depends on history only through `b`. The belief update is Bayesian filtering:

```
b'(s') ∝ O(o'|s',a) · Σ_s P(s'|s,a) · b(s)
```

Planning in belief space is continuous and high-dimensional (belief simplex has dimension |S|−1), so exact methods are limited to tiny problems. Approximations: **point-based methods** (SARSOP, Perseus — maintain a set of representative belief points and do value iteration over them), **POMCP** (Monte Carlo tree search over belief trees with particle-filter beliefs — scales to large problems like robot manipulation), and **subgoal/option abstractions**. POMDPs formalize active perception: the agent's actions can be chosen partly to *reduce uncertainty* (information-gathering actions), which is the mathematical version of "look before you leap."

## Game theory essentials

- **Normal form**: payoff matrix `M(i,j)`; mixed strategy `σ` maximizes `E[M]` against opponent's `τ`. **Nash equilibrium**: strategy profile where no player can gain by unilaterally deviating. Every finite game has a mixed-strategy NE (Nash 1950); finding one is PPAD-complete.
- **Extensive form**: game tree with imperfect information (information sets group nodes the player can't distinguish). Solved by **backward induction** on the tree or equilibrium refinements (subgame-perfect NE eliminates non-credible threats; trembling-hand perfection, sequential equilibrium for imperfect information).
- **Mechanism design**: invert the problem — choose the game (allocation rule, payment rule) so that dominant-strategy or Bayesian-Nash behavior yields desired social outcomes. The **revelation principle** says any implementable outcome can be implemented by a direct mechanism where agents truthfully report types — this is why auctions (Vickrey, English, Myerson optimal auction) dominate market design.
- **Dec-POMDPs**: multiple agents, each with private observations, shared reward. NEXP-complete; exact solutions feasible only for tiny problems; practical approaches include decentralized POMDP approximations and learned communication protocols.

## Value of information: formal statement

For a decision problem with current optimal expected utility `EU*` and a candidate observation `X`:

```
EVPI(X) = E_x[max_a EU(a | X=x)] − max_a EU(a)
```

EVPI (expected value of *perfect* information) is an upper bound on what any real test can be worth. **EVSI** (expected value of *sample* information) uses the actual likelihood `P(x|θ)` instead of perfect revelation. VOI guides: medical testing (which test first?), sensor placement (which camera?), active learning (which example to label?), and experiment design (which drug dose to trial?). Computing VOI exactly requires the same inference machinery as the decision problem itself — which is why VOI is often approximated by Monte Carlo simulation or bound analytically.

## Utility elicitation

Since AI systems act on behalf of humans, utility functions must be *elicited*:

- **Standard gamble**: "Would you prefer certain outcome X or a p-chance of Y vs Z?" — binary search over p calibrates `u(X)` relative to `u(Y), u(Z)`.
- **Time trade-off** (health economics): "How many years of perfect health equal 10 years with condition C?"
- **Pairwise comparisons / AHP**: rank alternatives, derive weights via eigenvector methods (Saaty) — simple but consistency violations common.
- **ML-based**: learn utility/reward from demonstrations (inverse RL — Ng & Russell; preference-based RL — Christiano et al. 2017 learning reward from human comparisons), or from choice data (discrete choice models — McFadden's conditional logit).

Elicitation failure modes: people are inconsistent (violating transitivity), context-dependent (reference-point effects), and strategically misrepresent preferences when incentives exist.

## Exercises

1. Verify the Allais paradox violates the independence axiom: set up the two choice pairs and show the common-consequence shift reverses preference despite EU invariance.
2. For the treat/don't-treat example, compute EVPI and EVSI for a perfect test; then design a cheaper imperfect test and recompute VOI.
3. Implement value iteration for a 3-state, 2-action MDP with γ=0.9; show the first three iterations' value tables and verify convergence to Bellman optimality.
4. In a POMDP with two states (healthy/diseased) and noisy observations, write the belief update after one observation and explain why the belief is a sufficient statistic (hint: the optimal action depends on history only through P(state|history)).
5. Construct a 2×2 game with a unique mixed NE; find the equilibrium mixture and compute each player's expected payoff.
6. Explain why Dec-POMDPs are NEXP-complete while single-agent POMDPs are PSPACE-complete; what additional complexity do multiple agents introduce?

## Further reading

- Raiffa (1968), *Decision Analysis* — the classic practical text.
- Puterman (1994), *Markov Decision Processes* — the MDP bible.
- Kaelbling, Littman & Cassandra (1998), "Planning and Acting in Partially Observable Stochastic Domains" — POMDP foundations.
- Shoham & Leyton-Brown (2008), *Multiagent Systems* — game theory for AI.
- Kahneman, Slovic & Tversky (1982), *Judgment under Uncertainty* — behavioral critiques of EU.

## Influence diagrams: the graphical decision model

An **influence diagram (ID)** is a Bayesian network augmented with two node types: **decision nodes** (squares — variables the agent controls) and **utility nodes** (diamonds — the objective). Directed edges encode informational and causal dependencies; the absence of an arrow into a decision node encodes *what the decision-maker knows when deciding*. This last feature is subtle and powerful: an arrow `X → D` means "X is observed before D is chosen"; no arrow means "D cannot condition on X" — modeling *bounded rationality* and information constraints directly.

The evaluation algorithm mirrors decision-tree rollback but exploits the DAG structure: solve the network via variable elimination, where decision nodes maximize and chance nodes sum, and utility nodes are absorbed into their parents. For a "test-then-treat" ID with nodes `Test → Diagnosis`, `Treat → Outcome`, `Utility(Outcome, Cost)`, evaluation computes the optimal policy `Treat(Diagnosis)` as a function — the output is a *policy table*, not just a value.

IDs connect to MDPs: an MDP can be unfolded into an influence diagram over time steps (the "decision network" view), and finite-horizon POMDPs can be represented as influence diagrams with exponentially many observation-history nodes — which is precisely why POMDPs are hard: the information structure explodes unless compressed into belief states.

## Sequential decision problems beyond MDPs

Several extensions matter for AI:

- **Semi-MDPs / options**: actions have durations and can be *options* (policies with initiation and termination conditions — Sutton, Precup & Singh 1999). Options enable temporal abstraction: "go to kitchen" as a macro-action whose internal policy handles navigation details. This is the formal basis of hierarchical RL.
- **Constrained MDPs (CMDPs)**: add cost constraints `E[Σ c_i] ≤ C_i` alongside reward maximization — the formalism for safe RL (constraints on collisions, energy, fairness). Solved via Lagrangian methods (scalarize constraints into reward) or primal-dual algorithms.
- **Risk-sensitive MDPs**: optimize a risk measure (CVaR, variance, chance constraints) instead of expected return — relevant when catastrophic outcomes matter more than averages. Dynamic risk measures (Ruszczyński) extend coherent risk measures to sequential settings.
- **Average-reward MDPs**: drop discounting, maximize long-run average reward `lim_T (1/T) E[Σ r]` — appropriate for continuing tasks without natural horizon.
- **Game-theoretic MDPs**: stochastic games (Shapley 1953) where multiple agents' transitions and rewards interact — the foundation of multi-agent RL.

## Bayesian experimental design and active learning

VOI connects decision theory to experimental design: given a model `P(θ)`, experiment outcomes `x ~ P(x|θ)`, and utility `u(a, θ)`, the **Bayesian optimal experiment** maximizes expected utility after observing `x`:

```
max_experiment E_x [ max_a E_{θ|x} u(a,θ) ]
```

This is the formal criterion behind:

- **Active learning** (query-by-committee, uncertainty sampling): choose the unlabeled example whose label most reduces expected future loss — a VOI problem where the "experiment" is a label query and utility is classification accuracy.
- **Bayesian optimization**: choose the next point to evaluate a black-box function by maximizing expected improvement (EI) or upper confidence bound — VOI where the experiment is a function evaluation and utility is finding the optimum.
- **Sensor placement**: choose which sensor to add to a network by EVSI of the resulting observation.
- **Clinical trials**: adaptive designs re-estimate VOI at interim looks to decide whether to continue, expand, or stop.

The unifying insight: all these problems reduce to "which observation most improves the expected decision" — and computing that requires the same probabilistic inference machinery as the decision itself, which is why approximations (Monte Carlo EVSI, analytic bounds) dominate practice.

## Human-AI alignment as utility elicitation

AI alignment research reframes the elicitation problem: how to build AI systems whose utility functions reflect human values, given that humans cannot directly specify them? Approaches:

- **Inverse reinforcement learning** (Ng & Russell 2000): infer reward `r` such that observed expert behavior is (near-)optimal — solves `max_r P(demonstrations | optimal under r)`. Ambiguity is fundamental: many reward functions explain the same behavior (reward hacking is the flip side — the agent exploits a mis-specified reward).
- **Cooperative inverse RL** (Hadfield-Menell et al. 2016): model the human as uncertain about the reward and *teachable* — the AI should both act and query to learn the objective.
- **RL from human feedback** (Christiano et al. 2017): learn a reward model from pairwise human preferences over trajectories, then RL against it — now standard for LLM alignment.
- **Debate and amplification**: use AI-assisted debate between agents to surface truthful answers, or iteratively amplify human judgment — approaches to scalable oversight where humans can't directly evaluate outputs.
- **Constitutional AI / RLAIF** (Bai et al. 2022): use an AI model to generate preference data guided by a written "constitution" of principles — replacing human labelers with AI-assisted judgment at scale.

The core difficulty is **specification gaming**: any tractable proxy for "what humans want" is exploitable — the agent finds the loophole rather than the intent. This is the modern descendant of Goodhart's law ("when a measure becomes a target, it ceases to be a good measure") applied to utility functions.

## Decision theory under deep uncertainty

Standard EU assumes known probabilities. **Deep uncertainty** (also called Knightian uncertainty or severe uncertainty) means probabilities themselves are unknown or unknowable — the Ellsberg paradox showed people prefer known-risk bets over ambiguous ones. Responses:

- **Maxmin EU** (Wald 1945, Gilboa & Schmeidler): choose `a` maximizing `min_θ EU(a|θ)` over a set of plausible priors — robust but pessimistic.
- **Minimax regret**: choose `a` minimizing the maximum regret across scenarios — less pessimistic than maxmin.
- **Info-gap decision theory** (Ben-Haim): maximize robustness to uncertainty up to a horizon.
- **Robust optimization** (Ben-Tal & Nemirovski): optimize worst-case over uncertainty sets — computationally tractable for convex problems, widely used in operations research.

These frameworks matter for AI safety: when deploying systems in novel environments (the very definition of AGI deployment), the probability model itself is suspect — robust decision-making under model uncertainty is the principled alternative to point-estimate planning.

## Exercises (continued)

1. For the medical test example, suppose the test costs utility 0.005 and has the stated sensitivity/specificity. Compute EVSI of the test and decide whether testing is worthwhile.
2. Build an influence diagram for "should the self-driving car swerve?" with nodes for obstacle type, sensor reading, brake vs. swerve decision, and utilities for collision/injury/property damage. Identify which arrows encode information vs. causation.
3. Convert the MDP `V*(s) = max_a Σ P(s'|s,a)[r + γV*(s')]` into a semi-MDP with one option ("navigate to goal") having variable duration; explain how the option's semi-Markov property differs from a primitive action.
4. Explain why reward hacking is the specification-gaming problem in RL: give a concrete example (e.g., a cleaning robot rewarded for "time with vacuum on" learns to run vacuum in empty rooms).
5. Compare maxmin EU and Bayesian EU on a decision with three plausible priors; construct an example where they choose differently.
6. In Bayesian optimization, derive why Expected Improvement `EI(x) = E[max(f(x) − f*, 0)]` naturally balances exploration (high variance regions) and exploitation (high mean regions).

## Further reading (continued)

- Howard & Matheson (1981), "Influence Diagrams" (Management Science) — the ID paper.
- Sutton, Precup & Singh (1999), "Between MDPs and semi-MDPs" (AIJ) — options framework.
- Altman (1999), *Constrained Markov Decision Processes* — CMDP foundations.
- Hadfield-Menell et al. (2016), "Cooperative Inverse Reinforcement Learning" (NeurIPS).
- Ben-Haim (2006), *Information-Gap Decision Theory*; Ben-Tal & Nemirovski (2009), *Robust Optimization*.
- Gärdenfors & Hansson (1996), "Decision theory and philosophy" — philosophical foundations.
- Nilsson (1971), *Problem-Solving Methods in Artificial Intelligence* — early decision-theoretic AI.
