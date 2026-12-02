---
title: "Case Study — AlphaGo and AlphaZero: Reinforcement Learning at Superhuman Level"
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/31_CASE_STUDIES_APPLICATIONS/alphago_alphazero.md
document_type: document
last_reviewed: 2026-11-29
domain_id: AIIS-31-CASE-03
author_agent: agent-support-collections
status: draft
created: 2026-11-29
last_updated: 2026-11-29
keywords: "[AlphaGo, AlphaZero, reinforcement learning, deep RL, game playing]"
evidence_labels: "[ESTABLISHED]"
---

# Case Study — AlphaGo and AlphaZero: Reinforcement Learning at Superhuman Level

## Problem / Context

In March 2016, DeepMind's AlphaGo defeated Lee Sedol 4–1 in Go — a milestone widely covered as the moment AI matched (and exceeded) top human intuition in a domain thought to require creativity rather than computation. The follow-up, AlphaZero (2017), generalized the approach across chess, shogi, and Go without human game data, demonstrating that self-play reinforcement learning could discover superhuman strategies from scratch. These are the canonical RL case studies: well-documented through Nature/Science papers, not just press.

## Method / Architecture

AlphaGo combined several established techniques into a working system:

- **Policy network** — a deep convolutional network trained on human expert games (supervised warm start), then refined by RL, predicting move probabilities from board state.
- **Value network** — a second network estimating win probability of board positions, reducing reliance on expensive Monte Carlo rollouts.
- **Monte Carlo Tree Search (MCTS)** — at play time, the agent ran MCTS guided by the networks: policy network narrows search, value network evaluates leaves, reducing the effective branching factor of Go's ~10^170 position space.
- **Training pipeline** — supervised learning on ~30M human positions → RL policy iteration via self-play → final MCTS-based play.

AlphaZero removed the human data entirely: pure self-play RL with a unified architecture (residual tower + policy/value heads) and MCTS acting as the policy-improvement operator. Trained for ~9 hours of TPUs on chess and ~24 hours on shogi to exceed Stockfish-class engines.

## Data

AlphaGo: ~30 million positions from human KGS games for supervised warm start. AlphaZero: *zero* human game data — only the rules of each game. This is the scientifically significant difference: AlphaZero showed superhuman performance was reachable without imitation, addressing the "data bottleneck" argument in game AI.

## Evaluation

Evaluation was head-to-head against the strongest available opponents:

- AlphaGo vs. Lee Sedol (2016): 4–1, with Move 37 in Game 2 widely cited as a creative, non-human-like move.
- AlphaGo vs. Ke Jie (2017): 3–0.
- AlphaZero vs. Stockfish (chess), Elmo (shogi), AlphaGo Lee (Go): 100–0, 100–0, and 100–0 respectively in the paper's reported matches (games limited to openings to avoid repetition).
- Elo-style ratings placed AlphaZero ~100+ points above prior engines on chess.

These are real, peer-reviewed results (Silver et al., *Nature* 2016; *Science* 2018) — among the most rigorous public demonstrations of RL.

## Results

- AlphaGo's win was a cultural and scientific milestone, but also revealed the brittleness of narrow RL: the system could not generalize to any task beyond Go.
- AlphaZero demonstrated that *search + learned evaluation + self-play* generalizes across games — a template later adapted to protein folding (AlphaFold shares the RL/search lineage).
- The compute cost was substantial but modest by frontier-AI standards (days on a few thousand TPUs), foreshadowing questions about RL's scalability to open-ended domains.

## Lessons Learned

- **Self-play beats imitation at the frontier.** Once a game is simulatable, self-play RL eventually exceeds human-data ceilings — the AlphaZero insight.
- **Search and learning are complementary.** MCTS converts learned priors into deeper effective search; neither alone suffices for Go-class branching factors.
- **Domain simulability is the gating constraint.** Go, chess, shogi worked because rules are exact and fast simulation exists. Real-world domains lack cheap, accurate simulators — the central obstacle to transferring these methods.
- **Evaluation via head-to-head play is clean but narrow.** Elo-style results don't measure robustness, efficiency, or generalization — the benchmark measured only one axis.
- **Narrow superhuman ≠ general intelligence.** AlphaGo/Zero remain striking demonstrations of specialized competence; they say little about language, abstraction, or transfer — contested interpretations notwithstanding.

## Failure Modes and Operational Details

RL systems like AlphaGo/Zero exhibit characteristic fragilities: **self-play collapse** — policies can converge to degenerate strategies that exploit simulator quirks rather than learning robust play; mitigated by diverse opponent pools and regularization. **Simulator dependence** — performance is bounded by simulator fidelity; Go/chess/shogi have exact simulators, real-world domains don't. **Compute concentration** — AlphaZero's results required thousands of TPUs for days; the approach doesn't scale to domains where simulation is expensive or impossible. **Evaluation narrowness** — head-to-head Elo measures only competitive strength, not robustness, efficiency, or generalization; a system can be superhuman yet brittle to distribution shift. **Transfer failure** — skills learned in one game don't transfer; each AlphaZero instance was trained per-game.

## Cross-References

- Division 04 chapters on reinforcement learning theory and deep RL (AIIS-04-*)
- Division 23 chapters on game-playing AI and domain applications (AIIS-23-*)
- `31_CASE_STUDIES_APPLICATIONS/gpt_chatgpt_deployment.md` — contrast: narrow superhuman vs. broad-but-shallow capability

## References

- Silver, D., et al. (2016). "Mastering the game of Go with deep neural networks and tree search." *Nature*, 529, 484–489.
- Silver, D., et al. (2017). "Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm." *arXiv:1712.01815* (later *Science* 2018 for AlphaZero chess/shogi results).
- Silver, D., et al. (2018). "A general reinforcement learning algorithm that masters chess, shogi, and Go through self-play." *Science*, 362(6419), 1140–1144.
- Schrittwieser, J., et al. (2020). "Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model." *Nature*, 588, 604–609 (MuZero — learned-model extension).
