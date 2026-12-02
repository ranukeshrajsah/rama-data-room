---
id: mf-game-theory
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Game Theory: Strategic Decision Making"
domain: mathematical_foundations
subdomain: game_theory
evidence_class: mathematically_proven
verification_status: textbook_standard
status: "IN PROGRESS"
abstract: "Game theory essentials: strategic games, Nash equilibrium, dominant strategies, zero-sum games, mechanism design, and applications in economics, computer science, and multi-agent systems."
keywords: [game theory, Nash equilibrium, dominant strategy, zero-sum, mechanism design, multi-agent systems, economics]
sources: [Osborne "An Introduction to Game Theory", Myerson "Game Theory", Shoham & Leyton-Brown "Multiagent Systems"]
related: [mf-optimization-convex, mf-stochastic-processes, mf-probability-theory]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/04_MATHEMATICAL_FOUNDATIONS/11_game_theory.md
document_type: document
last_reviewed: 2026-11-24
---

# Game Theory: Strategic Decision Making

## 1. Strategic games

A **strategic game** (normal form) consists of:
- **Players**: $N = \{1, 2, \ldots, n\}$
- **Strategies**: $S_i$ for each player $i$
- **Payoffs**: $u_i(s_1, \ldots, s_n)$ for each player

Players choose strategies simultaneously; payoffs determined by strategy profile.

### Examples

- **Prisoner's dilemma**: cooperate/defect; dominant strategy = defect
- **Matching pennies**: zero-sum game; no pure strategy equilibrium
- **Battle of sexes**: coordination game; multiple equilibria

## 2. Dominant strategies

A strategy $s_i$ **dominates** $s_i'$ if $u_i(s_i, s_{-i}) \geq u_i(s_i', s_{-i})$ for all $s_{-i}$.

**Strictly dominant**: $>$ for all $s_{-i}$.

**Iterated elimination**: remove dominated strategies repeatedly.

### Prisoner's dilemma

| | Cooperate | Defect |
|---|---|---|
| **Cooperate** | (3,3) | (0,5) |
| **Defect** | (5,0) | (1,1) |

Defect strictly dominates cooperate for both players — yet mutual cooperation would be better (3,3) > (1,1). Classic tension between individual and collective rationality.

## 3. Nash equilibrium

A **Nash equilibrium** is a strategy profile $(s_1^*, \ldots, s_n^*)$ where no player can benefit by unilaterally deviating:
$$u_i(s_i^*, s_{-i}^*) \geq u_i(s_i, s_{-i}^*) \quad \forall s_i$$

**Existence**: every finite game has at least one Nash equilibrium (possibly mixed) — Nash's theorem (1950).

### Finding Nash equilibria

- **Pure strategies**: check all profiles — $O(n^k)$ for $k$ strategies
- **Mixed strategies**: solve indifference equations — linear algebra
- **Support enumeration**: enumerate possible supports

### Examples

- **Matching pennies**: unique mixed equilibrium (50/50 each)
- **Battle of sexes**: two pure equilibria + one mixed
- **Prisoner's dilemma**: unique pure equilibrium (defect, defect)

## 4. Zero-sum games

A game is **zero-sum** if $\sum_i u_i(s) = 0$ for all $s$. Two-player zero-sum:
$$u_1(s) = -u_2(s)$$

### Minimax theorem

For finite zero-sum games:
$$\max_{s_1} \min_{s_2} u_1(s_1, s_2) = \min_{s_2} \max_{s_1} u_1(s_1, s_2) = v$$

where $v$ is the **value** of the game.

**Significance**: optimal strategies exist; can be found via linear programming.

### Examples

- **Matching pennies**: value = 0
- **Rock-paper-scissors**: value = 0
- **Poker**: value = expected winnings

## 5. Mechanism design

**Mechanism design**: design rules of interaction to achieve desired outcomes.

### Applications

- **Auctions**: first-price, second-price (Vickrey), English — design for revenue/efficiency
- **Voting**: design voting rules satisfying fairness criteria
- **Markets**: design market mechanisms for efficient allocation

### Revelation principle

Any implementable outcome can be implemented by a direct mechanism where players truthfully report types — simplifies design.

## 6. Applications in computer science

### Multi-agent systems

- **Distributed AI**: agents with conflicting goals — game theory for coordination
- **Autonomous vehicles**: strategic interactions at intersections
- **Resource allocation**: auctions, markets for computing resources

### Network protocols

- **TCP congestion control**: game-theoretic analysis of flow control
- **Routing**: selfish routing vs. system-optimal — price of anarchy
- **Spectrum allocation**: game theory for wireless networks

### Algorithmic game theory

- **Price of anarchy**: ratio of Nash equilibrium to optimal — measures inefficiency of selfish behavior
- **Mechanism design for computation**: design algorithms/markets for strategic agents

### Economics

- **Auction theory**: revenue maximization, efficient allocation
- **Market design**: matching markets (school choice, kidney exchange)
- **Industrial organization**: oligopoly, competition

## 7. Advanced topics

### Bayesian games

Players have private information (types); beliefs about others' types. Nash equilibrium in types.

### Repeated games

Players interact multiple times; strategies depend on history. Enables cooperation (tit-for-tat in prisoner's dilemma).

### Evolutionary game theory

Strategies evolve via natural selection; stable strategies = evolutionarily stable strategies (ESS).

## 8. Summary

Game theory studies strategic interactions: players choose strategies to maximize payoffs. Nash equilibrium is the central solution concept — no player benefits from unilateral deviation. Zero-sum games have minimax solutions; mechanism design shapes incentives for desired outcomes. Applications span economics (auctions, markets), computer science (multi-agent systems, network protocols), and beyond — making game theory essential for understanding strategic behavior in interconnected systems.
