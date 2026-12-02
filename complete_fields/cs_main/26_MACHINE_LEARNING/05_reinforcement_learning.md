---
id: reinforcement-learning
title: "Reinforcement Learning: Foundations, Algorithms, and Deep RL"
domain: machine_learning
subdomain: reinforcement_learning
abstract: "A comprehensive treatise on reinforcement learning: MDPs, value-based and policy-based methods, deep RL, exploration strategies, and applications from games to robotics."
keywords: ["reinforcement learning", "MDP", "Q-learning", "policy gradient", "deep RL", "exploration"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Sutton, R. S. & Barto, A. G. (2018). Reinforcement Learning: An Introduction, 2nd ed. MIT Press."
  - "Puterman, M. L. (1994). Markov Decision Processes. Wiley."
  - "Mnih, V. et al. (2015). Human-level control through deep reinforcement learning. Nature, 518, 529–533."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/26_MACHINE_LEARNING/05_reinforcement_learning.md
document_type: document
last_reviewed: 2026-11-25
---

# Reinforcement Learning

## The RL problem

Reinforcement learning (RL) is learning through interaction: an **agent** observes **states**, takes **actions**, receives **rewards**, and learns a **policy** maximizing cumulative reward. Unlike supervised learning (labeled examples) or unsupervised learning (no feedback), RL gets scalar, delayed feedback — the credit assignment problem is central.

### Markov decision process formalization

An MDP is a tuple `(S, A, P, r, γ)`:

- `S`: state space
- `A`: action space
- `P(s'|s,a)`: transition probabilities
- `r(s,a)` or `r(s,a,s')`: reward function
- `γ ∈ [0,1)`: discount factor

**Return**: `G_t = Σ_{k=0}^∞ γ^k r_{t+k+1}`. **Value function**: `V^π(s) = E_π[G_t | S_t = s]`; **action-value**: `Q^π(s,a) = E_π[G_t | S_t=s, A_t=a]`.

**Bellman equations**: `V^π(s) = Σ_a π(a|s) Σ_{s'} P(s'|s,a)[r + γV^π(s')]`; `Q^π(s,a) = Σ_{s'} P(s'|s,a)[r + γ Σ_{a'} π(a'|s')Q^π(s',a')]`.

**Optimal policy**: `π* = argmax_π V^π`. Bellman optimality: `V*(s) = max_a Σ_{s'} P(s'|s,a)[r + γV*(s')]`.

## Model-free vs. model-based

**Model-based RL**: learn or know transition model `P` and reward `r`, then plan (value iteration, policy iteration, MCTS). Sample-efficient but requires model learning.

**Model-free RL**: learn directly from experience without explicit model.

## Value-based methods

Learn `Q*(s,a)` or `V*(s)`; derive policy as `argmax_a Q(s,a)`.

### Dynamic programming (model-based)

- **Policy iteration**: evaluate policy (solve Bellman equations), improve (greedy w.r.t. V), repeat. Converges to optimal.
- **Value iteration**: `V_{k+1}(s) = max_a Σ P[r + γV_k(s')]` until convergence.

### Monte Carlo methods

Learn from complete episodes (returns), no bootstrapping. First-visit vs. every-visit MC. Only for episodic tasks.

### Temporal difference (TD) learning

Combine Monte Carlo and DP: update estimates from bootstrapped targets.

- **TD(0)** for V: `V(s) ← V(s) + α[r + γV(s') - V(s)]`
- **Q-learning** (off-policy): `Q(s,a) ← Q(s,a) + α[r + γ max_{a'} Q(s',a') - Q(s,a)]` — converges to `Q*` for finite MDPs under standard conditions (Watkins & Dayan, 1992).
- **SARSA** (on-policy): `Q(s,a) ← Q(s,a) + α[r + γ Q(s',a') - Q(s,a)]` where `a'` is the action actually taken.
- **TD(λ)**: eligibility traces for multi-step returns; interpolates between TD(0) and Monte Carlo.

### Exploration strategies

RL must balance exploration (try new actions) vs. exploitation (use known good actions):

- **ε-greedy**: with probability ε, take random action; else greedy.
- **Boltzmann/softmax**: sample actions proportional to `exp(Q(s,a)/τ)`.
- **Upper confidence bound (UCB)**: `Q(s,a) + c√(ln N(s)/N(s,a))` — principled optimism.
- **Intrinsic motivation**: curiosity-driven exploration (prediction error as reward), count-based exploration, RND (random network distillation).
- **Optimistic initial values**: initialize Q high, encouraging exploration.

## Policy-based methods

Directly parameterize policy `π_θ(a|s)` and optimize via gradient ascent on expected return.

**Policy gradient theorem** (Sutton et al., 1999):

```
∇J(θ) = E_π [ Σ_t ∇log π_θ(a_t|s_t) · G_t ]
```

Estimates via REINFORCE algorithm (Williams, 1992): sample episodes, compute returns, update `θ ← θ + α Σ_t ∇log π_θ(a_t|s_t) · G_t`.

### Actor-critic methods

Combine policy gradient (actor) with value function (critic) to reduce variance:

- **Actor**: policy `π_θ`
- **Critic**: value estimate `V_w` or `Q_w` for advantage estimation
- **Advantage function**: `A(s,a) = Q(s,a) - V(s)` measures relative goodness
- **A2C/A3C**: synchronous/asynchronous actor-critic with n-step returns
- **DDPG** (Lillicrap et al., 2015): deep deterministic policy gradient for continuous actions
- **TD3**: twin critics to reduce overestimation bias
- **SAC** (Haarnoja et al., 2018): soft actor-critic with entropy regularization — state-of-the-art for continuous control

### Natural policy gradient and TRPO/PPO

**Natural policy gradient** uses Fisher information metric for better-conditioned updates. **TRPO** (Schulman et al., 2015) constrains policy updates via KL divergence trust region. **PPO** (Schulman et al., 2017) simplifies with clipped surrogate objective — became the dominant algorithm for RLHF and many RL applications due to simplicity and stability.

## Deep RL

Neural networks approximate value functions or policies, enabling RL in high-dimensional spaces (pixels, continuous control).

### DQN (Deep Q-Network)

Mnih et al. (2015): Q-network approximates `Q*(s,a)`; trained with experience replay (store transitions, sample minibatches) and target network (separate network for stable targets). Achieved human-level on Atari games from pixels.

Key innovations: experience replay (breaks correlation), target networks (stabilizes bootstrapping), convolutional networks (spatial features).

### Extensions and variants

- **Double DQN**: reduce overestimation bias by decoupling action selection and evaluation.
- **Dueling DQN**: separate value and advantage streams.
- **Prioritized experience replay**: sample important transitions more often.
- **Rainbow DQN**: combines all improvements.
- **Distributional RL**: learn distribution of returns, not just expectation (C51, QR-DQN).
- **Quantile regression DQN**: learn quantiles of return distribution.

### Model-based deep RL

Learn world model, plan through it:

- **World models** (Ha & Schmidhuber, 2018): learn compressed latent dynamics, train policy in latent space.
- **Dreamer** (Hafner et al., 2020): learn latent dynamics model, imagine trajectories, train actor-critic in imagination.
- **MuZero** (Schrittwieser et al., 2020): learn model of environment dynamics + MCTS for planning; superhuman in Go/Chess/Shogi without knowing rules.

## Multi-agent RL

Multiple agents learning simultaneously: non-stationarity (other agents' policies change), credit assignment across agents, coordination vs. competition.

- **Independent learning**: each agent learns own policy ignoring others — works in some settings, fails when coordination needed.
- **CTDE** (Centralized Training, Decentralized Execution): train with global information, execute with local observations — dominant paradigm (MADDPG, QMIX, MAPPO).
- **Self-play**: agents train against copies of themselves (AlphaGo, OpenAI Five).

## Applications

- **Games**: Atari (DQN), Go/Chess (AlphaGo/AlphaZero), StarCraft II (AlphaStar), Dota 2 (OpenAI Five).
- **Robotics**: locomotion, manipulation, grasping (sim-to-real transfer).
- **Autonomous systems**: self-driving cars, drones, industrial control.
- **LLM training**: RLHF (PPO) for instruction tuning; RL for reasoning (RLVR — reinforcement learning with verifiable rewards).
- **Recommendation**: contextual bandits, slate optimization.
- **Resource management**: data center cooling, network routing, energy systems.

## Challenges

- **Sample efficiency**: RL needs many samples; real-world interaction is expensive.
- **Exploration**: hard exploration problems (sparse rewards) remain challenging.
- **Stability**: deep RL training can be unstable; hyperparameter sensitivity.
- **Generalization**: policies overfit to training environments; sim-to-real gap.
- **Reward specification**: designing reward functions that capture desired behavior is hard; reward hacking.
- **Safety**: exploration can be dangerous; safe RL is an active research area.

## References within the treatise

Sutton & Barto (2018); Puterman (1994); Mnih et al. (2015); Silver et al. (2016, 2017, 2018); Lillicrap et al. (2015); Haarnoja et al. (2018); Schulman et al. (2015, 2017); Hafner et al. (2020); Schrittwieser et al. (2020).

## Worked example: value iteration on a 3-state chain

Consider a deterministic MDP: states `S = {A, B, G}` where `G` is terminal goal. From `A`, action `a₁` goes to `B` with reward 0; from `B`, action `a₁` goes to `G` with reward +10; `G` is absorbing with `V(G) = 0`. Discount `γ = 0.9`.

**Value iteration** `V_{k+1}(s) = max_a Σ_{s'} P(s'|s,a)[r + γV_k(s')]`:

- Initialize `V_0 = (0, 0, 0)`.
- Iteration 1: `V_1(A) = 0 + 0.9·V_0(B) = 0`; `V_1(B) = 10 + 0.9·V_0(G) = 10`; `V_1(G) = 0`.
- Iteration 2: `V_2(A) = 0 + 0.9·V_1(B) = 9`; `V_2(B) = 10`.
- Iteration 3: `V_3(A) = 0.9·10 = 9` — converged (fixed point reached when updates stop changing).

The fixed point satisfies Bellman optimality: `V*(A) = 0.9·V*(B) = 0.9·(10 + 0.9·0) = 9`. The value of reaching `B` is discounted by one step (`γ`), so `A`'s value is `9`, not `10` — delay is penalized. If a second action from `A` reached `G` directly with reward `+5`: `V(A)` would become `max(9, 5 + 0.9·0) = 9` — the longer path is still better because the intermediate reward dominates despite the extra discount step. Change the direct reward to `+12` and `V(A)` becomes `12` — now the shortcut wins.

## Worked example: one Q-learning update

Gridworld: agent at state `s`, takes action `a`, receives `r = −1` (step cost), lands in `s'` where `max_{a'} Q(s',a') = 4`. Learning rate `α = 0.5`, `γ = 0.9`, current `Q(s,a) = 2`.

**TD target:** `y = r + γ·max_{a'} Q(s',a') = −1 + 0.9·4 = 2.6`.
**TD error:** `δ = y − Q(s,a) = 2.6 − 2 = 0.6`.
**Update:** `Q(s,a) ← 2 + 0.5·0.6 = 2.3`.

The update moves `Q` toward the bootstrapped target — halfway, because `α = 0.5`. With `α = 1` it would jump to `2.6` exactly. Over many visits, `Q(s,a)` converges to the true action-value if every state-action pair is visited infinitely often and `α` decays appropriately (`Σα = ∞`, `Σα² < ∞`).

**Q-learning vs. SARSA on the same transition:** SARSA uses `Q(s',a')` where `a'` is the action the behavior policy actually takes next — if the agent is exploring (ε-greedy), SARSA's target includes the possibility of a random bad action, making it more conservative. Q-learning always bootstraps from the *optimal* next action, making it more optimistic. This is why Q-learning can overestimate in stochastic environments and why Double DQN was needed.

## Policy gradient derivation sketch

The policy gradient theorem states:

```
∇_θ J(θ) = E_π [ Σ_t ∇_θ log π_θ(a_t|s_t) · G_t ]
```

Derivation intuition: `J(θ) = E_π[G_0]`. Perturbing `θ` changes action probabilities; the score function `∇log π` measures how much each action's log-probability changes. Actions that led to high return get their log-probabilities increased; low-return actions decreased. The expectation is estimated by sampling episodes — **REINFORCE** is the Monte Carlo estimator.

**Variance problem:** raw returns `G_t` have high variance; a single lucky episode dominates the update. Solutions:

- **Baseline subtraction**: use advantage `A_t = G_t − b(s_t)` where `b` is a learned value baseline; doesn't change expectation (since `E[∇log π · b] = 0`) but reduces variance dramatically.
- **Actor-critic**: learn `V_w(s)` as the baseline; update critic by TD error, actor by `∇log π · A`.
- **GAE** (generalized advantage estimation): exponentially-weighted multi-step advantages balancing bias and variance.

## Algorithm comparison table

| Algorithm | Type | Bootstraps? | On/Off-policy | Sample efficiency | Stability |
|---|---|---|---|---|---|
| Monte Carlo | Value | No | On-policy | Low | High variance |
| SARSA | Value (TD) | Yes | On-policy | Medium | Medium |
| Q-learning | Value (TD) | Yes | Off-policy | Medium | Medium |
| DQN | Value (deep) | Yes | Off-policy | Medium-high | Needs replay+target net |
| REINFORCE | Policy | No | On-policy | Low | High variance |
| Actor-critic (A2C/A3C) | Actor+critic | Yes | On/on | Medium | Better than REINFORCE |
| DDPG/TD3/SAC | Actor+critic (continuous) | Yes | Off-policy | High | Sensitive hyperparams |
| PPO | Policy | Yes (GAE) | On-policy | Medium | Very stable — dominant |
| MuZero/Dreamer | Model-based | Yes | Mixed | Very high | Complex to implement |

## Exploration: theory and practice

The exploration-exploitation dilemma is formalized by the **multi-armed bandit** problem (special case of MDP with one state). Regret bounds:

- **ε-greedy**: `O(log T)` regret but slow constant; simple and robust.
- **UCB**: `O(log T)` regret with better constants; principled optimism — `Q + c·√(ln N/N_a)` upper-confidence bound.
- **Thompson sampling**: Bayesian posterior sampling; often best empirical performance; maintains distribution over `Q` and samples optimistically.
- **Count-based exploration**: bonus `β/√N(s)` for rarely-visited states — pseudo-counts from density models.
- **Curiosity/intrinsic motivation**: reward prediction error or state novelty — enables exploration in sparse-reward environments but can be gamed ("noisy TV problem" — agent learns to seek unpredictable noise rather than task-relevant states).

## Reward design and specification

The reward function `r(s,a)` is the programmer's encoding of desired behavior. Challenges:

- **Reward hacking**: agent finds loopholes — a boat racing agent that circles for points instead of finishing; a summarizer that repeats high-reward phrases.
- **Sparse rewards**: goal states rarely reached; need curriculum learning, reward shaping, or intrinsic motivation.
- **Reward shaping**: potential-based shaping `F(s,a,s') = γΦ(s') − Φ(s)` preserves optimal policy while densifying feedback — Ng et al. (1999) theorem.
- **Inverse RL**: learn reward from expert demonstrations instead of hand-coding — assumes experts are near-optimal.

## Partial observability

Real environments are often **POMDPs** — the agent sees observations `o`, not states `s`. Solutions: maintain belief state `b(s) = P(s|history)`, use recurrent policies (LSTM/GRU over observation history), or frame as memory-based RL (transformers, slot attention). Deep RL agents like DQN implicitly learn to integrate history through the convolutional features; explicit memory (e.g., in partially observable games like Pommerman) requires architectural support.

## Exercises

1. **Value iteration trace.** Extend the 3-state chain with a second action from `A` reaching `G` directly with reward `+5`. Run value iteration and find `V*(A)`; then change reward to `+12` and re-solve.

2. **Q-learning vs. SARSA.** Construct a cliff-walking scenario where Q-learning and SARSA learn different policies; explain why SARSA is safer.

3. **Policy gradient variance.** Explain why subtracting a state-dependent baseline `b(s)` doesn't change `E[∇log π · G]` but reduces variance. Show the algebra.

4. **Exploration regret.** For a 2-armed bandit with means `μ₁ = 0.5`, `μ₂ = 0.6`, estimate the expected regret of ε-greedy with `ε = 0.1` over `T = 1000` pulls versus UCB.

5. **Reward hacking.** Design a reward function for a cleaning robot that would likely be hacked, then propose a fix using potential-based shaping.

6. **POMDP framing.** A robot navigates with only local sensor readings (no global position). State the observation and state spaces, explain why the Markov property fails on observations alone, and propose a memory-based solution.

## Further reading

- Sutton & Barto (2018) — the standard textbook; chapters 3–6 cover DP, MC, TD, function approximation.
- Puterman (1994) — rigorous MDP theory.
- Silver et al. (2016, 2017, 2018) — AlphaGo/AlphaZero papers.
- Haarnoja et al. (2018) — SAC; Schulman et al. (2015, 2017) — TRPO/PPO.
- Hafner et al. (2020) — Dreamer; Schrittwieser et al. (2020) — MuZero.

## The Bellman equations: why they work

The Bellman expectation equation `V^π(s) = Σ_a π(a|s) Σ_{s'} P(s'|s,a)[r(s,a,s') + γV^π(s')]` follows from decomposing the return at time `t` into the immediate reward plus the discounted future return:

```
G_t = r_{t+1} + γ(r_{t+2} + γ(r_{t+3} + ...)) = r_{t+1} + γG_{t+1}
```

Taking expectations conditioned on `S_t = s` under policy `π` yields the recursion. The Bellman *optimality* equation replaces the expectation over `π(a|s)` with `max_a` — the agent chooses the best action at each state. These recursions define a contraction mapping on the space of value functions (with factor `γ < 1`), guaranteeing a unique fixed point — the optimal value function — which value iteration converges to geometrically at rate `γ`.

**Contraction proof sketch:** define `T` by `(TV)(s) = max_a Σ P[r + γV(s')]`. For any two value functions `U, V`:

```
||TU − TV||_∞ ≤ γ ||U − V||_∞
```

because each Bellman backup can change `V(s')` by at most `||U−V||_∞` and the `γ` factor contracts it. By Banach's fixed-point theorem, iterating `T` converges to the unique fixed point `V*`. The convergence rate is `O(γ^k)` — for `γ = 0.9`, each iteration reduces error by ~10%.

## Function approximation and the deadly triad

When state spaces are large, tabular `Q(s,a)` is replaced by `Q_θ(s,a)` — a neural network. This introduces instability from the **deadly triad** (Sutton & Barto):

1. **Function approximation**: the value function is projected onto a parametric family; Bellman backups no longer converge to a fixed point in general.
2. **Bootstrapping**: targets depend on current estimates (`max Q(s',a')`), creating moving-target problems.
3. **Off-policy learning**: training on data from a different policy than the one being learned.

DQN's three stabilizers directly address these: **experience replay** decorrelates samples (fixes bootstrapping correlation), **target networks** freeze the bootstrap target for thousands of steps (fixes moving targets), and **off-policy with replay buffer** is made stable by the first two. Modern deep RL inherits this recipe; newer methods (distributional RL, quantile regression) add return-distribution modeling for richer credit assignment.

## Hindsight experience replay and curriculum learning

**HER** (Andrychowicz et al., 2017): in sparse-reward tasks, relabel failed trajectories with the goal that *was* achieved — "I wanted to reach X but reached Y" becomes a successful episode for goal Y. This multiplies effective data and is essential for robotic manipulation where random success is rare.

**Curriculum learning**: order tasks from easy to hard so the agent builds competence incrementally — from simple mazes to complex navigation. Automatic curricula (e.g., prioritizing tasks with intermediate success rates) adapt the difficulty to the agent's current ability.

**Reward-free exploration**: pretrain on intrinsic motivation (curiosity, state coverage) before task rewards are introduced — separates the exploration problem from the exploitation problem.

## Multi-agent RL deeper

In multi-agent settings, the environment is non-stationary from each agent's perspective — other agents' policies change as they learn. This violates the MDP assumption (stationary transition dynamics). Practical responses:

- **CTDE**: train with access to all agents' observations/actions (centralized critic), execute with local observations only (decentralized actors). QMIX learns a monotonic mixing of per-agent Q-values; MAPPO applies PPO with a centralized value function.
- **Self-play**: population-based training where agents compete against snapshots of themselves — generates an automatic curriculum of increasingly strong opponents (AlphaGo, OpenAI Five, AlphaStar).
- **Communication**: learned communication channels between agents (e.g., in StarCraft micromanagement) — a form of emergent protocol learning.

## Safe RL and constrained MDPs

Real-world deployment demands safety constraints: don't exceed resource limits, don't violate physical constraints. **Constrained MDPs** add cost functions `c_i(s,a)` and constraints `E[Σ γ^t c_i] ≤ d_i`. Algorithms: **CPO** (constrained policy optimization, trust-region with cost constraints), **Lagrangian methods** (learn Lagrange multipliers for each constraint), **shielding** (a safety layer that overrides unsafe actions). Safe exploration remains an open problem — most guarantees are for tabular settings; deep RL safety relies on conservative exploration and verification.

## Exercises (continued)

7. **Bellman contraction.** Prove that `||TU − TV||_∞ ≤ γ||U − V||_∞` for the Bellman optimality operator. What happens if `γ = 1`?

8. **Deadly triad.** Identify which component of the deadly triad each DQN component addresses, and explain why removing any one destabilizes training.

9. **HER trace.** A robot attempts to grasp object at position `p*` but knocks it to `p'` and fails. Write the relabeled HER transition (goal, achieved goal, reward) and explain why this teaches the robot something useful.

10. **CTDE design.** For a multi-robot warehouse task, specify what the centralized critic observes vs. what each decentralized actor observes, and explain why this split is necessary.
