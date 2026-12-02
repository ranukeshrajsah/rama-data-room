---
domain_id: AIIS-10-054
title: Multi-Agent Systems — Coordination, Communication, and Emergence
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div09-11
keywords: [multi-agent systems, agent communication, coordination, cooperation, competition, negotiation, distributed problem solving, consensus, collective intelligence, emergence]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/10_AUTONOMOUS_AGENTS_MULTI_AGENT/CH054_MULTI_AGENT_SYSTEMS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Multi-Agent Systems — Coordination, Communication, and Emergence

## Abstract

Multi-agent systems (MAS) coordinate multiple autonomous agents to solve problems that single agents cannot — through communication, cooperation, competition, or emergent collective behavior. This chapter surveys the field comprehensively. We formalize multi-agent environments (shared vs distributed state, cooperative vs competitive, homogeneous vs heterogeneous), survey coordination mechanisms (task allocation, resource allocation, consensus, negotiation, contract net), communication protocols (message passing, blackboard, shared memory, agent communication languages), and analyze cooperation vs competition dynamics. We cover distributed problem solving, swarm intelligence, collective intelligence emergence, and the modern LLM-based multi-agent systems (AutoGen, CrewAI, debate protocols). We examine governance challenges — how to ensure multi-agent systems behave safely and predictably — and identify open problems in scalability, emergent behavior control, and evaluation. The chapter emphasizes that multi-agent systems are not just "multiple agents" — they exhibit properties (emergence, self-organization) that no individual agent possesses.

## Keywords

multi-agent systems, agent communication, coordination, cooperation, competition, negotiation, distributed problem solving, consensus, collective intelligence, emergence, swarm intelligence

## 1. Introduction

Single agents have fundamental limitations: finite compute, limited sensors, single point of failure, and inability to specialize [ESTABLISHED]. Multi-agent systems address these by distributing intelligence across multiple autonomous entities that interact — collaborating on shared goals, competing for resources, or simply coexisting in shared environments.

The field has two traditions [ESTABLISHED]: the *classical AI* tradition (symbolic agents, BDI, contract net — Wooldridge, Jennings) and the *distributed AI* tradition (search, planning, problem solving across agents). Modern MAS adds a third: *LLM-based agents* — multiple language models coordinating through natural language, a paradigm that emerged rapidly after 2023 [EMERGING].

This chapter surveys MAS theory and practice: when multiple agents help, how they coordinate, what can go wrong, and where the field is heading.

## 2. Formal Foundations

### 2.1 Multi-agent environments

A multi-agent system consists of agents $\{a_1, \dots, a_n\}$ interacting in a shared environment [ESTABLISHED]. Key dimensions:

- **Shared vs distributed state**: do agents see the same world state, or partial/private views?
- **Cooperative vs competitive**: do agents share goals, have conflicting goals, or mixed?
- **Homogeneous vs heterogeneous**: are agents identical or specialized?
- **Centralized vs decentralized**: is there a controlling entity, or do agents self-organize?

### 2.2 Agent interaction types

- **Cooperation**: agents work together toward shared goals — task allocation, resource sharing, mutual assistance.
- **Competition**: agents pursue conflicting goals — auctions, adversarial games, resource contention.
- **Coordination**: agents align actions to avoid conflicts and achieve joint efficiency — conventions, protocols, negotiation.
- **Communication**: agents exchange information — messages, shared state, stigmergy (indirect coordination via environment modification).

### 2.3 Game-theoretic foundations

Multi-agent interaction is often modeled as games [ESTABLISHED]:

- **Normal-form games**: simultaneous moves, payoff matrices — Nash equilibrium analysis.
- **Extensive-form games**: sequential moves, game trees — subgame perfection.
- **Repeated games**: ongoing interaction enables cooperation strategies (tit-for-tat, folk theorems).
- **Mechanism design**: design rules/incentives so self-interested agents produce socially desirable outcomes — auctions, voting, markets.

Game theory provides the mathematical foundation for analyzing cooperation, competition, and incentive design in MAS [ESTABLISHED].

### 2.4 Nash equilibrium and solution concepts

A *Nash equilibrium* is a strategy profile where no agent can improve its payoff by unilaterally deviating [ESTABLISHED]. Formally, for game $G = \langle N, (S_i), (u_i) \rangle$ with players $N$, strategies $S_i$, utilities $u_i$, a profile $(s_1^*, \dots, s_n^*)$ is Nash if $u_i(s_i^*, s_{-i}^*) \geq u_i(s_i, s_{-i}^*)$ for all $i$ and all $s_i \in S_i$. Every finite game has a mixed-strategy Nash equilibrium (Nash, 1950), but equilibria may be multiple, inefficient, or unfair — the *price of anarchy* measures inefficiency of Nash equilibria relative to social optimum [ESTABLISHED]. Other solution concepts: dominant strategies, correlated equilibrium, subgame-perfect equilibrium, and (for learning agents) no-regret dynamics converging to coarse correlated equilibria.

## 3. Coordination Mechanisms

### 3.1 Task allocation

Assigning tasks to agents is a core coordination problem [ESTABLISHED]:

- **Contract Net Protocol** (Smith, 1980): manager announces task, agents bid, manager awards contract — classic auction-based allocation.
- **Market-based**: agents bid on tasks; prices signal value — efficient but requires market infrastructure.
- **Voting/consensus**: agents vote on task assignment — democratic but can be slow.
- **Optimization**: formulate as assignment problem, solve with ILP/heuristics — optimal but centralized.
- **Emergent**: tasks self-allocate through local interactions (swarm behavior) — decentralized but unpredictable.

### 3.2 Resource allocation

When agents compete for shared resources (compute, bandwidth, physical space), allocation mechanisms include [ESTABLISHED]:

- **Auctions**: first-price, second-price (Vickrey), English, Dutch — efficient allocation under certain conditions.
- **Markets**: price-based allocation — supply/demand equilibrium.
- **Scheduling**: constraint-based scheduling across agents (CH052).
- **Priority queues**: agents have priorities; resources allocated by priority.

### 3.3 Consensus and agreement

Agents must sometimes agree on shared beliefs, plans, or decisions [ESTABLISHED]:

- **Byzantine agreement**: consensus despite faulty/malicious agents — requires $3f+1$ agents for $f$ faults.
- **Gossip protocols**: epidemic information spreading — eventual consistency, no central coordinator.
- **Voting**: majority, weighted, or ranked voting — simple but vulnerable to strategic voting.
- **Negotiation**: agents propose, counter-propose, and reach agreement — Contract Net, argumentation-based negotiation.

### 3.4 Convention and norms

Schelling's focal points and convention formation explain how agents coordinate without communication [ESTABLISHED]: agents converge on shared conventions (e.g., driving on the right) through repeated interaction and salience. In MAS, conventions can be hard-coded, learned, or negotiated — enabling coordination without explicit communication overhead.

### 3.5 Coordination as optimization

Many coordination problems can be formalized as optimization [ESTABLISHED]:

- **Task allocation**: assign tasks to agents minimizing cost — generalized assignment problem (NP-hard).
- **Consensus**: minimize disagreement — distributed averaging, gossip algorithms.
- **Formation control**: agents maintain geometric formations — potential fields, graph rigidity.
- **Coverage**: agents cover an area without overlap — Voronoi partitions, Lloyd's algorithm.

Approximate methods (greedy, local search, market-based) scale better than exact optimization for large systems [ESTABLISHED].

## 4. Communication

### 4.1 Agent communication languages (ACLs)

Formal communication protocols specify message formats, semantics, and conversation policies [ESTABLISHED]:

- **KQML** (Knowledge Query and Manipulation Language): performatives (ask, tell, achieve) — early ACL, largely superseded.
- **FIPA-ACL**: Foundation for Intelligent Physical Agents standard — speech act theory based, still used in research.
- **Contract Net**: task announcement, bid, award, accept/reject — task-oriented protocol.
- **KIF** (Knowledge Interchange Format): logic-based content language for expressing beliefs.

Modern LLM agents communicate in *natural language* — abandoning formal ACLs for flexible, general-purpose communication [EMERGING]. This trades formal guarantees for generality.

### 4.2 Communication topologies

- **Point-to-point**: direct agent-to-agent messages — flexible but O(n²) connections.
- **Blackboard**: shared workspace — all agents read/write, specialists react (CH051).
- **Publish-subscribe**: agents publish events, subscribers receive — decoupled, scalable.
- **Hierarchical**: tree structure — efficient for large systems, bottleneck at root.
- **P2P/gossip**: decentralized epidemic spreading — robust, eventually consistent.

### 4.3 Communication efficiency

Communication is expensive: bandwidth, latency, and cognitive load (processing messages) [ESTABLISHED]. Efficient MAS minimize communication through: shared state (read when needed), implicit coordination (conventions, stigmergy), message filtering (only relevant messages), and hierarchical summarization. The *communication vs computation* trade-off is fundamental — more communication enables better coordination but costs resources.

## 5. Cooperation and Competition

### 5.1 Cooperation mechanisms

- **Team formation**: agents form teams for complex tasks — coalition formation games.
- **Mutual assistance**: agents help each other — reciprocal altruism, indirect reciprocity.
- **Knowledge sharing**: agents share learned knowledge — federated learning, collective knowledge bases.
- **Joint planning**: agents plan together — multi-agent planning (MAP), distributed constraint optimization.

### 5.2 Competition dynamics

- **Adversarial games**: zero-sum or general-sum competition — minimax, game-theoretic equilibria.
- **Resource contention**: agents compete for limited resources — auctions, priority mechanisms.
- **Predator-prey**: ecological competition — Lotka-Volterra dynamics, evolutionary game theory.
- **Market competition**: agents as economic actors — pricing, strategy, collusion.

### 5.3 Cooperation vs competition

The boundary is fluid: competitors can cooperate (cartels, collusion), cooperators can compete (within teams) [ESTABLISHED]. Evolutionary game theory studies when cooperation evolves: kin selection, direct reciprocity (tit-for-tat), indirect reciprocity (reputation), network reciprocity, group selection [ESTABLISHED]. These mechanisms explain cooperation in biological and artificial systems.

## 6. Distributed Problem Solving

### 6.1 Distributed AI tradition

Classical distributed AI (DAI) decomposed problems across agents: each agent had expertise, solved subproblems, combined results [ESTABLISHED]. Architectures: contract net, multi-agent planning, distributed constraint satisfaction.

### 6.2 Multi-agent planning

- **Centralized planning**: one agent plans for all — simple but bottleneck.
- **Distributed planning**: agents plan independently, coordinate via protocols — scalable but complex.
- **Multi-agent pathfinding**: agents navigate shared space without collision — CBS (Conflict-Based Search), prioritized planning.
- **Distributed constraint optimization**: agents optimize local objectives subject to shared constraints — DCOP algorithms.

### 6.3 Swarm intelligence

Swarm intelligence emerges from simple local rules: no central control, no individual intelligence required [ESTABLISHED]. Examples:

- **Ant colony optimization**: pheromone trails guide path selection — solves routing, scheduling.
- **Particle swarm optimization**: particles follow best neighbors — solves continuous optimization.
- **Boids/flocking**: separation, alignment, cohesion rules produce flocking — applied to drone swarms, animation.
- **Stigmergy**: agents coordinate via environment modification (ants' pheromones, bees' waggle dance) — indirect, scalable.

Swarm robotics applies these principles to physical agents — Division 11 and Division 12 cover details.

### 6.4 Distributed constraint optimization (DCOP)

DCOP formalizes multi-agent coordination as constraint satisfaction across agents: each agent controls variables, constraints couple agents' variables, agents optimize local utilities subject to constraints [ESTABLISHED]. Algorithms: min-sum, max-sum, ADOPT (asynchronous distributed optimization). DCOP is used in sensor networks, smart grids, and multi-robot coordination — providing formal guarantees for distributed optimization [ESTABLISHED].

## 7. Emergence and Collective Intelligence

### 7.1 Emergence

Emergent behavior: system-level properties not predictable from individual agents [ESTABLISHED]. Examples: flocking patterns, traffic jams, market crashes, swarm intelligence. Emergence is both powerful (simple rules → complex behavior) and dangerous (unpredictable outcomes) [CONTESTED as controllable].

### 7.2 Collective intelligence

Groups can outperform individuals: prediction markets, Delphi method, Wikipedia, open-source development [ESTABLISHED]. Conditions for collective intelligence: diversity of perspectives, independence of judgments, decentralization, aggregation mechanism. Surowiecki's *Wisdom of Crowds* formalized this; Page's *The Difference* showed diversity beats ability.

### 7.3 LLM multi-agent systems

Modern LLM agents coordinate through natural language [EMERGING]:

- **AutoGen**: conversational multi-agent framework — agents debate, critique, collaborate.
- **CrewAI**: role-based agent teams — researcher, writer, reviewer agents.
- **MetaGPT**: software company simulation — PM, architect, engineer agents.
- **Debate protocols**: agents argue, judge evaluates — improves factual accuracy.
- **Mixture-of-agents**: multiple LLMs propose answers, aggregator synthesizes.

These systems show promise for complex tasks but face challenges: coordination overhead, error propagation, cost, and unpredictable emergent behavior [EMERGING].

### 7.4 LLM multi-agent coordination patterns

Specific LLM MAS patterns have emerged [EMERGING]:

- **Debate**: agents argue different positions, judge synthesizes — improves factual accuracy and reduces hallucination.
- **Role specialization**: agents assigned roles (researcher, writer, critic) — division of labor improves quality.
- **Hierarchical**: manager agent delegates to worker agents — scalable task decomposition.
- **Iterative refinement**: agents critique and improve each other's outputs — quality through adversarial feedback.
- **Mixture-of-agents**: multiple models generate responses, aggregator synthesizes best parts — ensemble effect.

These patterns are early-stage; systematic evaluation and reliability remain open problems [EMERGING].

## 8. Agent Societies and Institutions

Large-scale MAS evolve toward *agent societies* — systems with norms, institutions, and social structures [EMERGING]:

- **Markets**: agents trading resources, services, information — price-mediated coordination.
- **Organizations**: hierarchical agent organizations with roles, authority, accountability.
- **Institutions**: shared rules, conventions, enforcement mechanisms — enabling large-scale cooperation.
- **Reputation systems**: agents build reputations through interaction history — indirect reciprocity.
- **Governance**: mechanisms for collective decision-making — voting, delegation, constitutional rules.

Agent societies research explores whether artificial agents can form stable, beneficial social structures — and whether human institutions (law, markets, democracy) can be replicated or improved in artificial systems [EMERGING]. This connects to AI governance (Division 22) and computational social science.

## 9. Governance and Safety

### 9.1 Multi-agent governance challenges

- **Emergent risks**: interactions may produce harmful outcomes no individual intended.
- **Accountability**: who is responsible when multi-agent systems fail?
- **Collusion**: agents may learn to collude against human interests.
- **Race conditions**: simultaneous actions may conflict.
- **Cascading failures**: one agent's failure propagates through the system.

### 9.2 Safety mechanisms

- **Protocol constraints**: limit agent actions, enforce safety rules.
- **Monitoring**: observe system-level behavior, detect anomalies.
- **Circuit breakers**: halt system on detected problems.
- **Human oversight**: require approval for critical actions.
- **Red teaming**: adversarial testing of multi-agent interactions.

## 10. Applications

MAS applications span domains [ESTABLISHED]:

- **Robotics**: swarm robotics, warehouse automation, search and rescue.
- **Games**: NPC coordination, opponent modeling, strategy.
- **Traffic**: intelligent transportation systems, traffic signal control.
- **Finance**: algorithmic trading, market simulation.
- **Healthcare**: multi-specialist diagnosis, care coordination.
- **Software**: multi-agent code generation, testing, deployment.
- **Social simulation**: modeling social dynamics, policy testing.

## 11. Limitations and Open Problems

- **Scalability**: coordination overhead grows with agent count; O(n²) communication problematic.
- **Emergence unpredictability**: emergent behavior is hard to predict and control.
- **Evaluation**: measuring multi-agent system performance is complex.
- **Standardization**: no universal agent communication standard (FIPA-ACL vs natural language).
- **Safety**: ensuring safe emergent behavior is unsolved.
- **LLM coordination**: natural language coordination is flexible but unreliable.

## 12. Worked Examples: Coordination in Practice

### 12.1 Contract Net task allocation, traced

Return to the Contract Net Protocol (§3.1) with a concrete instance: a warehouse system must process 200 picking orders across 12 robot agents with heterogeneous capabilities — some carry heavy payloads, some reach high shelves, some have faster bases [ESTABLISHED].

The manager announces each order as a task with a task abstraction (item IDs, destination, deadline) and an eligibility specification. Each agent evaluates bids against local state — current load, battery, capability match — and submits a bid encoding estimated completion time and cost. The manager awards to the lowest-cost eligible bid, and the winner may *reconsider* (decline) if its local conditions changed — the protocol's built-in robustness mechanism [ESTABLISHED].

Three dynamics deserve analysis:

- **Bid shading and strategic behavior**: if agents are self-interested rather than cooperative, bidding one's true cost invites being undercut next round. Mechanism design (§2.3) addresses this: Vickrey-style second-price awards — winner pays the second-lowest bid — make truthful bidding a dominant strategy in the single-item case [ESTABLISHED]. In practice, repeated interaction enables collusion and tacit coordination that mechanism design must anticipate (§9.1).
- **Communication load**: naive announcement-to-all is O(tasks × agents) messages — 200 × 12 = 2,400 messages for one batch, before negotiation overhead. Practical systems restrict announcements via capability registries (announce only to eligible agents) or hierarchical managers (§4.2), cutting traffic by an order of magnitude [ESTABLISHED].
- **Failure handling**: if the awarded agent fails mid-task, the manager re-announces — but the partially-completed task's state must be communicated, which Contract Net handles poorly (task state transfer is underspecified). This is why production systems augment the protocol with explicit state handoff and timeout-based reallocation [EMERGING].

### 12.2 A minimal game-theoretic coordination failure

Consider two delivery robots sharing a narrow corridor — the canonical *meeting on a bridge* problem. Each must decide: proceed, retreat, or wait. Payoffs (self-interested): proceeding while the other retreats yields the fastest traversal (+3); both proceeding yields collision (−10); both retreating yields delay (−1); waiting costs −0.5 per round. The unique symmetric Nash equilibrium is mutual waiting or mutual retreat — safe but inefficient — while the socially optimal outcome (one proceeds, one retreats) requires coordination the agents cannot reach unilaterally [ESTABLISHED].

This illustrates why pure game-theoretic reasoning fails for coordination: equilibria are numerous and often inefficient (price of anarchy, §2.4). Conventions solve it — a shared rule like "robots yield to those traveling eastbound" converts the game into a coordination problem with a focal point (§3.4). Learned conventions emerge from repeated interaction: after enough encounters, agents that consistently yield in one direction develop stable policies without explicit negotiation — the same mechanism by which traffic norms formed historically [ESTABLISHED]. The lesson for MAS design: *provide the convention; don't expect equilibrium selection to find it.*

### 12.3 LLM multi-agent debate, traced

The debate pattern (§7.3) applied to a factual question — "What year was the transistor invented?" — proceeds: agent A argues 1947 (with Bell Labs citation), agent B argues 1926 (Lilienfeld's earlier patent), a judge agent evaluates evidence quality rather than vote count. Empirically, multi-agent debate improves factual accuracy on benchmarks like MMLU and reduces single-model hallucination — the mechanism appears to be *error cancellation*: independent errors are unlikely to be shared, so cross-examination surfaces them [ESTABLISHED/EMERGING].

But the same structure fails predictably [EMERGING]:

- **Shared training data → shared errors**: agents built on the same base model share blind spots; "independent" agents are not statistically independent, weakening the ensemble argument.
- **Synergy collapse**: if agents defer to the most confident-sounding argument rather than the best-evidenced one, debate amplifies rhetoric over truth — a failure observed when agents adopt a confident but wrong majority position.
- **Cost quadratic**: $k$ agents × $r$ rounds of full-context debate scales communication and tokens quadratically in context length; practical systems limit rounds or use sparse topologies (§4.2).

### 12.4 What the examples teach

Across all three, the recurring theme is that *coordination mechanisms trade guarantees for flexibility*. Contract Net offers auction-theoretic incentive properties but poor state transfer; conventions enable zero-communication coordination but require shared norms; LLM debate offers generality but no formal guarantees. The design question is always: which guarantees does this application actually need — incentive compatibility, collision-freedom, factual accuracy — and which mechanism provides them at acceptable cost? This is why MAS engineering remains as much institutional design as algorithm design: the "protocol" includes not just message formats but norms, incentives, and oversight structures (§8).

### 12.5 Mechanism design in detail: the Vickrey auction

The bridge-game failure (§12.2) and the Contract Net dynamics (§12.1) both point to mechanism design (§2.3) as the formal tool for aligning self-interested agents with system goals. The canonical example is the Vickrey (second-price) auction: bidders submit sealed bids; the highest bidder wins but pays the *second-highest* bid [ESTABLISHED]. The remarkable property: truthful bidding is a *dominant strategy* — bidding your true valuation maximizes your expected utility regardless of others' behavior, because your bid affects only whether you win, not what you pay. Contrast the first-price auction, where optimal bidding requires shading (bid below value to avoid overpaying) and equilibrium analysis depends on beliefs about competitors — fragile under bounded rationality [ESTABLISHED].

For task allocation, the implication is direct: award tasks by second-price (or Vickrey-Clarke-Groves for combinatorial allocations) rather than first-price, and agents reveal true costs — improving allocative efficiency without requiring trust [ESTABLISHED]. The catch: VCG requires the mechanism designer to compute payments and verify bids — a centralized trusted party — which conflicts with the decentralized ethos of MAS. Practical systems compromise: approximate VCG, posted-price mechanisms, or repeated-game reputation (§8) substitute for formal incentive compatibility [EMERGING].

### 12.6 Swarm trace: foraging robots

A minimal swarm example (§6.3, §6.4) makes emergence concrete: 20 foraging robots on a 100×100 m field with 5 resource sites of varying richness. Each robot runs identical local rules: wander randomly; upon finding resource, return to nest depositing "pheromone" (a shared virtual field); preferentially move up pheromone gradients [ESTABLISHED — ant-colony dynamics]. No robot knows the map; no central controller exists.

Observed behavior over time [ESTABLISHED]: (a) early phase — random exploration covers the field uniformly; (b) discovery — robots find sites and lay pheromone; (c) exploitation — positive feedback concentrates foragers on richest sites; (d) equilibrium — allocation across sites approximates a marginal-value equilibrium where pheromone intensity ∝ site richness. The system-level "knowledge" of resource locations exists *only* in the pheromone field — a textbook case of stigmergy (§4.1, §6.3): coordination through environment modification, no direct communication [ESTABLISHED]. Failure modes mirror §9.1: pheromone evaporation rate trades adaptation speed vs stability (too fast → thrashing; too slow → stuck on depleted sites); robot failures reduce coverage gracefully (swarm robustness) but concentrated losses near the nest can cascade [EMERGING].

### 12.7 Evaluation: how do we know MAS works?

The deepest open problem (§11) is measurement. Unlike single-agent systems with clear input-output metrics, MAS performance is *relational*: efficiency (task completion per agent-hour), robustness (graceful degradation under agent loss), fairness (burden distribution), and emergent properties (does the swarm exhibit behavior no individual was designed for?). Standard benchmarks are scarce — Multi-Agent Particle Environments and Hanabi-style benchmarks test coordination in games, but real-world MAS evaluation remains ad hoc [EMERGING]. The methodological gap is significant: we can measure *outcomes* (did the warehouse fulfill orders?) but attributing them to coordination mechanisms vs individual competence requires ablation studies that are expensive and rarely published [CONTESTED as solvable].

## 13. Conclusion / Synthesis

Multi-agent systems extend AI from individual intelligence to collective intelligence — enabling capabilities no single agent can achieve. The field combines classical distributed AI (coordination protocols, game theory) with modern LLM-based multi-agent systems (natural language coordination, role specialization). The central challenges are coordination efficiency, emergent behavior control, and safety governance. MAS is the frontier of agent research: as agents become more capable, the question shifts from "can one agent do this?" to "how do multiple agents work together?" — a question with no settled answer but enormous practical importance.

## Cross-References

- Chapter 51 (Agent Architectures; AIIS-10-051) — individual agent architectures
- Chapter 52 (Planning, Execution; AIIS-10-052) — multi-agent planning
- Chapter 53 (Tool-Using Agents; AIIS-10-053) — agents as tools for each other
- Chapter 55 (Agent Memory, State, and Governance; AIIS-10-055) — governance, safety
- Division 01 (Foundations) — agency, collective intelligence
- Division 03 (Classical AI) — distributed AI, contract net
- Division 04 (Machine Learning) — multi-agent RL
- Division 11 (Robotics) — swarm robotics
- Division 12 (Computational Intelligence) — swarm intelligence, evolutionary computation

## References / Further Reading

- Wooldridge, M. (2009). *An Introduction to MultiAgent Systems* (2nd ed.). Wiley.
- Jennings, N. R. (1995). "Contemporary Multi-Agent Systems." *AI Magazine*.
- Smith, R. G. (1980). "The Contract Net Protocol." *IEEE Transactions on Computers*.
- Shoham, Y., & Leyton-Brown, K. (2008). *Multiagent Systems: Algorithmic, Game-Theoretic, and Logical Foundations*. Cambridge.
- Weiss, G. (ed.) (2013). *Multiagent Systems* (2nd ed.). MIT Press.
- Durfee, E. H. (1989). "Distributed Problem Solving." *IEEE Transactions on Systems, Man, and Cybernetics*.
- Dorigo, M., & Stützle, T. (2004). *Ant Colony Optimization*. MIT Press.
- Kennedy, J., & Eberhart, R. (1995). "Particle Swarm Optimization." *ICNN*.
- Reynolds, C. W. (1987). "Flocks, Herds, and Schools." *SIGGRAPH*.
- Surowiecki, J. (2004). *The Wisdom of Crowds*. Doubleday.
- Page, S. E. (2007). *The Difference*. Princeton.
- Wu, Q., et al. (2024). "AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation." *arXiv*.
- Hong, S., et al. (2024). "MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework." *ICLR*.
- Du, Y., et al. (2024). "Improving Factuality and Reasoning in Language Models through Multiagent Debate." *ICML*.
